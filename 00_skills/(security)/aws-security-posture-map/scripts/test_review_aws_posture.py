#!/usr/bin/env python3
"""Behavior tests for local AWS evidence smells."""

import unittest

from review_aws_posture import review


class AwsPostureTests(unittest.TestCase):
    def test_broad_allow_and_public_principal(self):
        result = review({"kind": "iam-policy", "document": {"Statement": [
            {"Effect": "Allow", "Action": "*", "Resource": "*"},
            {"Effect": "Allow", "Action": "s3:GetObject", "Resource": "*", "Principal": "*"},
            {"Effect": "Deny", "Action": "*", "Resource": "*"},
        ]}})
        ids = [item["id"] for item in result["findings"]]
        self.assertEqual(ids.count("broad_action"), 1)
        self.assertIn("unscoped_resource", ids)
        self.assertEqual(ids.count("public_principal"), 1)
        public = next(item for item in result["findings"] if item["id"] == "public_principal")
        self.assertEqual(public["severity"], "high")

    def test_condition_lowers_public_principal_and_service_wildcard_is_not_star(self):
        result = review({"kind": "iam-policy", "document": {"Statement": {
            "Effect": "Allow",
            "Action": "s3:*",
            "Resource": "arn:aws:s3:::bucket/*",
            "Principal": {"AWS": "*"},
            "Condition": {"StringEquals": {"aws:PrincipalOrgID": "o-example"}},
        }}})
        by_id = {item["id"]: item for item in result["findings"]}
        self.assertNotIn("broad_action", by_id)
        self.assertEqual(by_id["service_wildcard"]["severity"], "medium")
        self.assertNotIn("unscoped_resource", by_id)
        self.assertEqual(by_id["public_principal"]["severity"], "medium")

    def test_security_group_separates_admin_from_web(self):
        result = review({"kind": "security-group", "IpPermissions": [
            {"IpProtocol": "tcp", "FromPort": 22, "ToPort": 22, "IpRanges": [{"CidrIp": "0.0.0.0/0"}]},
            {"IpProtocol": "tcp", "FromPort": 443, "ToPort": 443, "IpRanges": [{"CidrIp": "0.0.0.0/0"}]},
            {"IpProtocol": "tcp", "FromPort": 443, "ToPort": 443, "IpRanges": [{"CidrIp": "10.0.0.0/8"}]},
        ]})
        ids = [item["id"] for item in result["findings"]]
        self.assertEqual(ids, ["public_admin_exposure", "public_web_listener"])

    def test_asff_keeps_cve_and_does_not_invent_one(self):
        present = review({"kind": "asff", "finding": {
            "Id": "arn:finding",
            "Title": "dependency",
            "Severity": {"Label": "HIGH"},
            "Resources": [{"Id": "arn:aws:ecr:repo"}],
            "Vulnerabilities": [{"Id": "CVE-2024-12345"}],
            "Compliance": {"Status": "FAILED"},
        }})
        item = present["findings"][0]
        self.assertEqual(item["cve_ids"], ["CVE-2024-12345"])
        self.assertEqual(item["compliance_status"], "FAILED")
        absent = review({"kind": "asff", "finding": {"Title": "config"}})
        self.assertIn("no_cve_in_evidence", absent["uncertainties"])

    def test_unknown_kind_and_empty_policy_fail_closed(self):
        self.assertEqual(review({"kind": "bucket"})["status"], "rejected")
        self.assertEqual(review({"kind": "iam-policy", "document": {}})["status"], "incomplete")
        self.assertEqual(review({"kind": "asff", "finding": {}})["status"], "rejected")


if __name__ == "__main__":
    unittest.main()
