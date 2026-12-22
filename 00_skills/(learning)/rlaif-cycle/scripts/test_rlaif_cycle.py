#!/usr/bin/env python3
"""Behavior checks for the RLAIF cycle helper."""

from __future__ import annotations

import tempfile
import unittest
from pathlib import Path

import rlaif_cycle as cycle


class RlaifCycleTests(unittest.TestCase):
    def test_question_skips(self):
        ungated = cycle.plan({"request": "O que este hook faz?", "files": "", "lines": 0})
        self.assertEqual(ungated["action"], "audit")
        self.assertIn("gate-missing", ungated["reasons"])
        self.assertEqual(
            ungated["required_gates"],
            ["spec-driven", "the-judge", "the-fool", "blind-tester"],
        )
        self.assertEqual(ungated["loop"], "rlaif-workspace-memory")
        gated = cycle.plan(
            {
                "request": "O que este hook faz?",
                "files": "",
                "lines": 0,
                "spec_driven": "pass",
                "judge": "pass",
                "fool": "pass",
                "blind_tester": "10",
            }
        )
        self.assertEqual(gated["action"], "skip")

    def test_failed_gate_forces_audit(self):
        result = cycle.plan(
            {
                "request": "O que este hook faz?",
                "files": "",
                "lines": 0,
                "spec_driven": "pass",
                "judge": "pass",
                "fool": "fail",
                "blind_tester": "pass",
            }
        )
        self.assertEqual(result["action"], "audit")
        self.assertIn("gate-failed", result["reasons"])

    def test_three_files_audit(self):
        result = cycle.plan({
            "request": "Implementar o ciclo",
            "files": "a.js,b.js,c.js",
            "lines": 20,
            "spec_driven": "pass",
            "judge": "pass",
            "fool": "pass",
            "blind_tester": "10",
        })
        self.assertEqual(result["action"], "audit")
        self.assertIn("multi-file", result["reasons"])

    def test_round_cap(self):
        result = cycle.plan(
            {
                "request": "Implementar o ciclo",
                "files": "a.js,b.js,c.js",
                "lines": 200,
                "round": 3,
                "spec_driven": "pass",
                "judge": "pass",
                "fool": "pass",
                "blind_tester": "10",
            }
        )
        self.assertEqual(result["action"], "skip")
        self.assertEqual(result["reasons"], ["round-cap"])

    def test_round_cap_does_not_skip_failed_gate(self):
        result = cycle.plan(
            {
                "request": "Implementar o ciclo",
                "files": "a.js,b.js,c.js",
                "lines": 200,
                "round": 3,
                "spec_driven": "pass",
                "judge": "pass",
                "fool": "pass",
                "blind_tester": "fail",
            }
        )
        self.assertEqual(result["action"], "audit")
        self.assertIn("gate-failed", result["reasons"])

    def test_packet_cap(self):
        result = cycle.packet(
            {"request": "x" * 5000, "diff": "y" * 40000, "rules": "z" * 8000, "files": "a.js"}
        )
        self.assertLessEqual(result["chars"], cycle.PACKET_MAX_CHARS)

    def test_packet_carries_gates(self):
        result = cycle.packet(
            {
                "request": "Incluir os gates no RLAIF",
                "files": "a.js",
                "rules": "read digest first",
                "spec_driven": "pass",
                "judge": "pass",
                "fool": "pass",
                "blind_tester": "10",
            }
        )
        self.assertIn("spec-driven: pass", result["text"])
        self.assertIn("blind-tester: 10", result["text"])
        self.assertIn("rlaif-workspace-memory", result["text"])

    def test_legal_request(self):
        body = cycle.build_request("packet")
        self.assertEqual(body["model"], "claude-haiku-5-5")
        self.assertEqual(body["thinking"], {"type": "disabled"})
        self.assertEqual(body["output_config"]["effort"], "high")

    def test_max_disabled_rejected(self):
        with self.assertRaises(ValueError):
            cycle.assert_legal_auditor_config("max", "disabled")

    def test_thinking_blocks_fail_closed(self):
        with self.assertRaises(ValueError):
            cycle.extract_text(
                {"content": [{"type": "thinking", "thinking": "nope"}, {"type": "text", "text": "{}"}]}
            )

    def test_learn_requires_evidence_and_promotes_repeat(self):
        with tempfile.TemporaryDirectory() as tmp:
            workspace = Path(tmp)
            (workspace / ".cursor" / "rules").mkdir(parents=True)
            first = cycle.learn(
                {
                    "verdict": "fix",
                    "findings": [{"severity": "should-fix", "rule": "keep packet bounded", "evidence": ""}],
                    "memory_candidates": [{"trigger": "heavy diff", "rule": "clip the packet", "evidence": ""}],
                },
                workspace,
            )
            self.assertGreaterEqual(len(first["rejected"]), 1)
            self.assertEqual(first["rules"], 0)
            verdict = {
                "verdict": "fix",
                "findings": [],
                "memory_candidates": [
                    {
                        "trigger": "heavy diff",
                        "rule": "clip the packet to 24000 chars",
                        "evidence": "scripts/rlaif_cycle.py",
                    }
                ],
            }
            cycle.learn(verdict, workspace)
            second = cycle.learn(verdict, workspace)
            self.assertEqual(second["rules"], 1)
            digest = (workspace / ".cursor" / "rules" / "rlaif-learned.md").read_text(encoding="utf-8")
            self.assertIn("clip the packet to 24000 chars", digest)
            self.assertIn("spec-driven", digest)
            self.assertIn("blind-tester", digest)
            self.assertIn("rlaif-workspace-memory", digest)

    def test_learn_refuses_secret(self):
        with tempfile.TemporaryDirectory() as tmp:
            workspace = Path(tmp)
            result = cycle.learn(
                {
                    "verdict": "fix",
                    "findings": [],
                    "memory_candidates": [
                        {
                            "trigger": "auth",
                            "rule": "store key",
                            "evidence": "AKIA" + "IOSFODNN7EXAMPLE",
                        }
                    ],
                },
                workspace,
            )
            self.assertTrue(any(item["reason"] == "secret" for item in result["rejected"]))


if __name__ == "__main__":
    unittest.main()
