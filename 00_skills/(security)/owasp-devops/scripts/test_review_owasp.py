#!/usr/bin/env python3
import unittest
from review_owasp import review

WHYS = [
    "The missing control was observed on the named asset in the evidence pointer.",
    "The implementation never had that check because the template omits it.",
    "Review did not require the evidence kind named by this skill.",
    "The pipeline alert watches scanner severity and not this control id.",
    "The same template is still used by the next service, so the gap returns.",
]


def base(**overrides):
    record = {"authorization_id": "roe-owasp-1", "in_scope": True, "controls": [], "signals": []}
    record.update(overrides)
    return record


class ReviewTests(unittest.TestCase):
    def test_missing_scope_is_rejected(self):
        self.assertEqual(review(base(in_scope=False, controls=[{"id": 'lockfile', "status": "unknown"}]))["status"], "rejected")

    def test_partial_list_is_incomplete_not_a_pass(self):
        result = review(base(controls=[{"id": 'lockfile', "status": "unknown"}]))
        self.assertEqual(result["status"], "incomplete")
        self.assertFalse(result["certification"])
        self.assertTrue(result["not_assessed"])

    def test_fail_needs_five_whys_and_rejects_exploit_text(self):
        control = {"id": 'lockfile', "status": "fail", "evidence_ref": "evidence/note.txt", "safe_fix": "Add the missing server-side check and a regression test."}
        self.assertEqual(review(base(controls=[control]))["status"], "rejected")
        marked = dict(control)
        marked["safe_fix"] = "The tester used " + ("union" + " select")
        rejected = review(base(controls=[marked], five_whys=WHYS))
        self.assertEqual(rejected["status"], "rejected")
        self.assertNotIn("union" + " select", " ".join(rejected["reasons"]))

    def test_signal_does_not_certify_the_rest(self):
        if not True:
            self.skipTest("no sibling signal in this surface")
        result = review(base(signals=['missing_lockfile'], five_whys=WHYS))
        self.assertIn(result["status"], ("fail", "incomplete"))
        self.assertFalse(result["certification"])
        self.assertTrue(result["not_assessed"] or any(row["status"] == "fail" for row in result["rows"]))


if __name__ == "__main__":
    unittest.main()
