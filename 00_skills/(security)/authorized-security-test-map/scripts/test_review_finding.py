#!/usr/bin/env python3
"""Behavior tests for the authorized finding gate."""

import unittest

from review_finding import review

WHYS = [
    "The login handler accepted a request without the object-level check.",
    "The new route was generated and merged with no authorization test.",
    "The pipeline has no gate that fails a route missing an authz test.",
    "The alert only watches dependency CVEs, so this class stayed silent.",
    "The generator template still omits the object-level check, so the next route can repeat it.",
]


def record(**overrides):
    base = {
        "authorization_id": "roe-2026-14",
        "in_scope": True,
        "asset": "app/orders.py",
        "weakness_class": "authz-gap",
        "evidence_ref": "evidence/orders-request.txt",
        "impact": "Another customer can read an order that is not theirs.",
        "falsifier": "A passing object-level test for two distinct customers would falsify this.",
        "safe_fix": "Check the order owner before returning the record, and add that test.",
        "five_whys": list(WHYS),
    }
    base.update(overrides)
    return base


class FindingGateTests(unittest.TestCase):
    def test_complete_record_is_accepted(self):
        result = review(record())
        self.assertEqual(result["status"], "accepted")
        self.assertIsNone(result["record"]["next_skill"])

    def test_known_cve_routes_without_rescoring(self):
        result = review(record(weakness_class="known-cve"))
        self.assertEqual(result["record"]["next_skill"], "cve-cvss-exposure-map")

    def test_missing_scope_and_short_chain_are_rejected(self):
        self.assertEqual(review(record(authorization_id="x"))["status"], "rejected")
        self.assertEqual(review(record(in_scope=False))["status"], "rejected")
        self.assertEqual(review(record(five_whys=WHYS[:4]))["status"], "rejected")
        self.assertEqual(review(record(five_whys=[WHYS[0]] * 5))["status"], "rejected")
        self.assertEqual(review(record(weakness_class="bug"))["status"], "rejected")

    def test_exploit_marker_is_rejected(self):
        payload = "union" + " select"
        result = review(record(impact="The tester used " + payload + " and the query changed."))
        self.assertEqual(result["status"], "rejected")
        self.assertNotIn(payload, " ".join(result["reasons"]))

    def test_cwe_class_is_accepted(self):
        result = review(record(weakness_class="CWE-639"))
        self.assertEqual(result["status"], "accepted")


if __name__ == "__main__":
    unittest.main()
