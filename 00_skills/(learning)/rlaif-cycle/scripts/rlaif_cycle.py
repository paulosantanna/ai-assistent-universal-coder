#!/usr/bin/env python3
"""Deterministic RLAIF gate: plan, pack, legal Haiku request, audit, learn."""

from __future__ import annotations

import hashlib
import json
import os
import re
import sys
import urllib.error
import urllib.request
from pathlib import Path

MODEL = "claude-haiku-5-5"
EFFORT = "high"
THINKING = {"type": "disabled"}
ANTHROPIC_VERSION = "2026-10-21"
PACKET_MAX_CHARS = 24000
DIGEST_MAX_RULES = 30
DIGEST_MAX_CHARS = 4000
MAX_AUDIT_ROUNDS = 2

SECRET_RE = re.compile(
    r"(sk-[A-Za-z0-9_-]{8,}|ghp_[A-Za-z0-9]{8,}|AKIA[0-9A-Z]{12,}|api[_-]?key\s*[:=]\s*\S+)",
    re.I,
)
EXPLICIT_RE = re.compile(
    r"\b(rlaif|ciclo rlaif|auditor haiku|auditar tarefa|revisar tarefa pesada)\b",
    re.I,
)
QUESTION_RE = re.compile(r"^(o que|qual|quais|como|why|what|how|when|onde|who)\b", re.I)
SECURITY_RE = re.compile(r"(auth|secret|crypto|password|token|permission|payment|oauth)", re.I)
ARCH_RE = re.compile(r"(^|/)(skills|hooks|manifests|schemas|rules)/", re.I)
DOC_RE = re.compile(r"\.(md|txt|rst)$", re.I)
REQUIRED_GATES = ("spec-driven", "the-judge", "the-fool", "blind-tester")
LOOP_ID = "rlaif-workspace-memory"
GATE_ALIASES = {
    "spec-driven": ("spec_driven", "spec-driven", "specDriven"),
    "the-judge": ("judge", "the_judge", "the-judge", "theJudge"),
    "the-fool": ("fool", "the_fool", "the-fool", "theFool"),
    "blind-tester": ("blind_tester", "blind-tester", "blindTester"),
}
LOOP_CONTRACT = "\n".join(
    [
        "## Loop contract",
        "",
        "Loop: rlaif-workspace-memory.",
        "Read this digest before acting.",
        "Every agent task runs spec-driven, the-judge, the-fool, and blind-tester.",
        "A missing or failed gate is a RLAIF audit signal and a redo with a new agent.",
        "Blind-tester scores 10/10 only. Gate results enter the RLAIF packet. Verified findings return to this digest.",
        "",
    ]
)


def sha256(text: str) -> str:
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def split_list(value) -> list[str]:
    if not value:
        return []
    if isinstance(value, list):
        return [str(item) for item in value if str(item)]
    return [item.strip() for item in str(value).split(",") if item.strip()]


def contains_secret(text: str) -> bool:
    return bool(SECRET_RE.search(text or ""))


def clip(text: str, limit: int) -> str:
    value = text or ""
    if len(value) <= limit:
        return value
    return value[: max(0, limit - 32)] + f"\n[truncated {len(value) - limit} chars]"


def gate_value(payload: dict, gate: str) -> str:
    for key in GATE_ALIASES[gate]:
        value = payload.get(key)
        if value is not None and str(value) != "":
            return str(value).strip().lower()
    return ""


def gate_report(payload: dict) -> dict:
    gates = {}
    missing = []
    failed = []
    reported = False
    for gate in REQUIRED_GATES:
        value = gate_value(payload, gate)
        gates[gate] = value or "unreported"
        if value:
            reported = True
        else:
            missing.append(gate)
        if value and value not in {"pass", "10", "10/10"}:
            failed.append(gate)
    return {"gates": gates, "missing": missing, "failed": failed, "reported": reported}


def plan(payload: dict) -> dict:
    request = str(payload.get("request") or "")
    files = split_list(payload.get("files"))
    lines = int(payload.get("lines") or 0)
    tests_failed = str(payload.get("tests_failed") or payload.get("tests-failed") or "").lower() in {
        "1",
        "true",
        "yes",
    }
    round_no = int(payload.get("round") or 1)
    report = gate_report(payload)
    base = {
        "model": MODEL,
        "effort": EFFORT,
        "thinking": THINKING["type"],
        "loop": LOOP_ID,
        "required_gates": list(REQUIRED_GATES),
        "gates": report["gates"],
    }
    reasons = []
    if EXPLICIT_RE.search(request):
        reasons.append("explicit-audit")
    if len(files) >= 3:
        reasons.append("multi-file")
    if lines >= 80:
        reasons.append("large-diff")
    if any(SECURITY_RE.search(path) for path in files):
        reasons.append("security-surface")
    if any(ARCH_RE.search(path.replace("\\", "/")) for path in files):
        reasons.append("architecture-surface")
    if tests_failed:
        reasons.append("tests-failed")
    if payload.get("known_error") or payload.get("known-error"):
        reasons.append("known-error")
    if report["missing"]:
        reasons.append("gate-missing")
    if report["failed"]:
        reasons.append("gate-failed")
    gate_broken = "gate-missing" in reasons or "gate-failed" in reasons
    if round_no > MAX_AUDIT_ROUNDS and not gate_broken:
        return {"action": "skip", "reasons": ["round-cap"], **base}

    docs_only = bool(files) and all(DOC_RE.search(path) for path in files)
    question_only = not files and bool(QUESTION_RE.search(request.strip()))
    light = (question_only or (docs_only and lines < 40 and len(files) <= 2)) and not EXPLICIT_RE.search(
        request
    ) and not tests_failed
    if not gate_broken and (not reasons or light):
        skip_reason = ["light-task"] if reasons else ["below-heavy-threshold"]
        return {"action": "skip", "reasons": skip_reason, **base}
    return {"action": "audit", "reasons": reasons, "maxRounds": MAX_AUDIT_ROUNDS, **base}


def packet(payload: dict) -> dict:
    request = clip(payload.get("request") or "", 2000)
    diff = clip(payload.get("diff") or "", 16000)
    rules = clip(payload.get("rules") or "", 4000)
    files = ", ".join(split_list(payload.get("files"))[:40])
    report = gate_report(payload)
    gate_lines = "\n".join(f"{gate}: {report['gates'][gate]}" for gate in REQUIRED_GATES)
    body = "\n\n".join(
        [
            "Review this bounded packet. Reply with JSON only.",
            f"Loop: {LOOP_ID}",
            f"Request:\n{request}",
            f"Files: {files or '(none)'}",
            f"Gates:\n{gate_lines}",
            f"Learned rules:\n{rules or '(none)'}",
            f"Diff or evidence:\n{diff or '(none)'}",
        ]
    )
    text = clip(body, PACKET_MAX_CHARS)
    if contains_secret(text):
        raise ValueError("packet contains a secret-like token")
    return {"text": text, "chars": len(text), "sha256": sha256(text), "maxChars": PACKET_MAX_CHARS}


def assert_legal_auditor_config(effort: str, thinking_type: str) -> None:
    if thinking_type == "disabled" and effort in {"max", "xhigh"}:
        raise ValueError("Haiku 5.5 rejects thinking disabled at xhigh or max")


def auditor_system() -> str:
    return (
        "You are the RLAIF auditor. Review the packet against the request, guardrails, and learned rules. "
        "Return one JSON object only, with keys verdict, findings, corrections, memory_candidates. "
        "verdict is pass, fix, or block. "
        "Each finding needs severity (blocker|should-fix|nit), evidence, and rule. "
        "Each correction is an instruction for the generator; do not claim you edited files. "
        "Each memory candidate needs trigger, rule, and evidence. "
        "Drop any candidate that lacks evidence. Do not include secrets or chain-of-thought."
    )


def build_request(packet_text: str) -> dict:
    assert_legal_auditor_config(EFFORT, THINKING["type"])
    return {
        "model": MODEL,
        "max_tokens": 4096,
        "thinking": {"type": THINKING["type"]},
        "output_config": {"effort": EFFORT},
        "system": auditor_system(),
        "messages": [{"role": "user", "content": packet_text or ""}],
    }


def extract_text(payload: dict) -> str:
    blocks = payload.get("content") if isinstance(payload, dict) else None
    if not isinstance(blocks, list):
        blocks = []
    if any(isinstance(block, dict) and block.get("type") == "thinking" for block in blocks):
        raise ValueError("auditor response contained thinking blocks")
    return "\n".join(
        str(block.get("text") or "")
        for block in blocks
        if isinstance(block, dict) and block.get("type") == "text"
    ).strip()


def parse_verdict(text: str) -> dict:
    raw = (text or "").strip()
    start = raw.find("{")
    end = raw.rfind("}")
    if start < 0 or end <= start:
        raise ValueError("auditor did not return JSON")
    data = json.loads(raw[start : end + 1])
    if data.get("verdict") not in {"pass", "fix", "block"}:
        raise ValueError("auditor verdict is invalid")
    data["findings"] = data.get("findings") if isinstance(data.get("findings"), list) else []
    data["corrections"] = data.get("corrections") if isinstance(data.get("corrections"), list) else []
    data["memory_candidates"] = (
        data.get("memory_candidates") if isinstance(data.get("memory_candidates"), list) else []
    )
    return data


def audit(packet_text: str, api_key: str | None = None) -> dict:
    key = api_key if api_key is not None else os.environ.get("ANTHROPIC_API_KEY")
    body = build_request(packet_text)
    if not key:
        return {
            "status": "blocked",
            "reason": "ANTHROPIC_API_KEY missing; Claude Code login cannot disable Haiku 5.5 thinking",
            "request": body,
        }
    request = urllib.request.Request(
        "https://api.anthropic.com/v1/messages",
        data=json.dumps(body).encode("utf-8"),
        headers={
            "content-type": "application/json",
            "x-api-key": key,
            "anthropic-version": ANTHROPIC_VERSION,
        },
        method="POST",
    )
    try:
        with urllib.request.urlopen(request, timeout=120) as response:
            payload = json.loads(response.read().decode("utf-8"))
    except urllib.error.HTTPError as exc:
        return {"status": "blocked", "reason": f"auditor HTTP {exc.code}", "request": body}
    verdict = parse_verdict(extract_text(payload))
    return {"status": "ok", "verdict": verdict, "request": body}


def fingerprint(candidate: dict) -> str:
    return sha256(f"{candidate.get('trigger') or ''}\n{candidate.get('rule') or ''}")[:16]


def ledger_path(workspace: Path) -> Path:
    return workspace / ".rlaif" / "ledger.json"


def load_ledger(workspace: Path) -> dict:
    path = ledger_path(workspace)
    if not path.is_file():
        return {"findings": {}}
    return json.loads(path.read_text(encoding="utf-8"))


def render_digest(rules: list[dict]) -> str:
    lines = [
        "---",
        'description: "Verified RLAIF rules the generator must read before acting"',
        "alwaysApply: true",
        "---",
        "# RLAIF learned rules",
        "",
        "Read these rules before acting. They come from audited heavy tasks.",
        "",
        LOOP_CONTRACT,
    ]
    if not rules:
        lines.append("No promoted rules yet.")
    else:
        for rule in rules:
            lines.append(
                f"- [{rule['id']}] {rule['trigger']} -> {rule['rule']} Evidence: {rule['evidence']}"
            )
    return clip("\n".join(lines) + "\n", DIGEST_MAX_CHARS)


def write_digest(workspace: Path, rules: list[dict]) -> dict:
    text = render_digest(rules)
    written = []
    targets = [workspace / ".cursor" / "rules" / "rlaif-learned.md"]
    notebook = workspace / ".notebook"
    if notebook.is_dir():
        targets.append(notebook / "rlaif-digest.md")
    for target in targets:
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(text, encoding="utf-8")
        written.append(str(target))
    return {"text": text, "written": written}


def learn(verdict: dict, workspace: Path) -> dict:
    ledger = load_ledger(workspace)
    rejected = []
    promoted = []
    candidates = list(verdict.get("memory_candidates") or [])
    for item in verdict.get("findings") or []:
        if item and item.get("severity") != "nit":
            candidates.append(
                {
                    "trigger": item.get("rule") or item.get("severity"),
                    "rule": item.get("rule") or item.get("evidence"),
                    "evidence": item.get("evidence"),
                    "severity": item.get("severity"),
                }
            )
    for candidate in candidates:
        trigger = str(candidate.get("trigger") or "").strip()
        rule = str(candidate.get("rule") or "").strip()
        evidence = str(candidate.get("evidence") or "").strip()
        if not trigger or not rule or not evidence:
            rejected.append({"reason": "missing-evidence"})
            continue
        if contains_secret(f"{trigger}\n{rule}\n{evidence}"):
            rejected.append({"reason": "secret"})
            continue
        item_id = fingerprint({"trigger": trigger, "rule": rule})
        previous = ledger["findings"].get(item_id) or {"count": 0}
        nxt = {
            "id": item_id,
            "trigger": trigger,
            "rule": rule,
            "evidence": evidence,
            "severity": candidate.get("severity") or "should-fix",
            "count": int(previous.get("count") or 0) + 1,
        }
        ledger["findings"][item_id] = nxt
        if nxt["severity"] == "blocker" or nxt["count"] >= 2:
            promoted.append(nxt)
    rules = [
        item
        for item in ledger["findings"].values()
        if item.get("severity") == "blocker" or int(item.get("count") or 0) >= 2
    ]
    rules.sort(key=lambda item: int(item.get("count") or 0), reverse=True)
    rules = rules[:DIGEST_MAX_RULES]
    ledger_path(workspace).parent.mkdir(parents=True, exist_ok=True)
    ledger_path(workspace).write_text(json.dumps(ledger, indent=2) + "\n", encoding="utf-8")
    digest = write_digest(workspace, rules)
    return {
        "status": "ok",
        "promoted": promoted,
        "rejected": rejected,
        "digestChars": len(digest["text"]),
        "rules": len(rules),
    }


def parse_args(argv: list[str]) -> dict:
    out = {"_": []}
    i = 0
    while i < len(argv):
        token = argv[i]
        if token.startswith("--"):
            key = token[2:]
            nxt = argv[i + 1] if i + 1 < len(argv) else None
            if nxt is None or nxt.startswith("--"):
                out[key] = True
            else:
                out[key] = nxt
                i += 1
        else:
            out["_"].append(token)
        i += 1
    return out


def read_text(path_value: str) -> str:
    return Path(path_value).read_text(encoding="utf-8")


def main(argv: list[str]) -> int:
    args = parse_args(argv)
    command = (args.get("_") or [None])[0]
    workspace = Path(args.get("workspace") or os.getcwd()).resolve()

    if command == "plan":
        result = plan(
            {
                "request": args.get("request") or "",
                "files": args.get("files") or "",
                "lines": args.get("lines") or 0,
                "tests_failed": args.get("tests-failed"),
                "known_error": args.get("known-error"),
                "round": args.get("round") or 1,
                "spec_driven": args.get("spec-driven") or args.get("spec_driven"),
                "judge": args.get("judge"),
                "fool": args.get("fool"),
                "blind_tester": args.get("blind-tester") or args.get("blind_tester"),
            }
        )
        print(json.dumps(result, indent=2))
        return 0

    if command == "packet":
        result = packet(
            {
                "request": read_text(args["request-file"]) if args.get("request-file") else (args.get("request") or ""),
                "diff": read_text(args["diff-file"]) if args.get("diff-file") else (args.get("diff") or ""),
                "rules": read_text(args["rules-file"]) if args.get("rules-file") else (args.get("rules") or ""),
                "files": args.get("files") or "",
                "spec_driven": args.get("spec-driven") or args.get("spec_driven"),
                "judge": args.get("judge"),
                "fool": args.get("fool"),
                "blind_tester": args.get("blind-tester") or args.get("blind_tester"),
            }
        )
        if args.get("out"):
            out = Path(args["out"])
            out.parent.mkdir(parents=True, exist_ok=True)
            out.write_text(result["text"], encoding="utf-8")
        print(json.dumps({k: result[k] for k in ("chars", "sha256", "maxChars")}, indent=2))
        return 0

    if command == "request":
        packet_text = read_text(args["packet"]) if args.get("packet") else (args.get("text") or "")
        print(json.dumps(build_request(packet_text), indent=2))
        return 0

    if command == "audit":
        packet_text = read_text(args["packet"]) if args.get("packet") else (args.get("text") or "")
        result = audit(packet_text)
        if args.get("out"):
            out = Path(args["out"])
            out.parent.mkdir(parents=True, exist_ok=True)
            out.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
        print(json.dumps({"status": result["status"], "reason": result.get("reason"), "verdict": result.get("verdict")}, indent=2))
        return 0 if result["status"] == "ok" else 2

    if command == "learn":
        verdict = json.loads(read_text(args["verdict"]))
        result = learn(verdict, workspace)
        print(json.dumps(result, indent=2))
        return 0

    if command == "digest":
        ledger = load_ledger(workspace)
        rules = [
            item
            for item in (ledger.get("findings") or {}).values()
            if item.get("severity") == "blocker" or int(item.get("count") or 0) >= 2
        ]
        rules.sort(key=lambda item: int(item.get("count") or 0), reverse=True)
        result = write_digest(workspace, rules[:DIGEST_MAX_RULES])
        print(json.dumps({"chars": len(result["text"]), "written": result["written"]}, indent=2))
        return 0

    print("Usage: rlaif_cycle.py plan|packet|request|audit|learn|digest", file=sys.stderr)
    return 1


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
