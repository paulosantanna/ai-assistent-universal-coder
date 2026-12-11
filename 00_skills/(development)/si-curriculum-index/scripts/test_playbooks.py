import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
PLAYBOOKS = ROOT / "playbooks" / "staff-ai"
NAMES = (
    "frontier-generalist.playbook.md",
    "frontier-specialist.playbook.md",
    "repair-existing.playbook.md",
    "embed-existing-system.playbook.md",
    "add-modules.playbook.md",
)
ORDER = (
    r"totalSecurity_v1",
    r"(?<![\w-])spec-driven(?!-)",
    r"spec-driven-lean",
    r"the-fool",
    r"the-judge",
    r"si-sdd",
    r"chromatic-mega-brain",
    r"delegation-auditor",
    r"cinco porques",
    r"staff-tdd-code-builder",
    r"\bEDD\b",
    r"9\.8",
)


class PlaybookGateTest(unittest.TestCase):
    def test_five_playbooks_keep_gate_order(self):
        for name in NAMES:
            text = (PLAYBOOKS / name).read_text(encoding="utf-8")
            positions = []
            for pattern in ORDER:
                match = re.search(pattern, text)
                self.assertIsNotNone(match, f"{name} missing {pattern}")
                positions.append(match.start())
            self.assertEqual(positions, sorted(positions), name)

    def test_specialist_names_the_specialty_before_design(self):
        text = (PLAYBOOKS / "frontier-specialist.playbook.md").read_text(encoding="utf-8")
        self.assertLess(text.index("specialty.md"), text.index("### E1"))
        self.assertIn("non_goals", text)


if __name__ == "__main__":
    unittest.main()
