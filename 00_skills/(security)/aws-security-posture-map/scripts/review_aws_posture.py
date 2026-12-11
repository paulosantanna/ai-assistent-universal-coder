#!/usr/bin/env python3
"""Static smells in local AWS evidence. Does not call AWS and does not simulate IAM."""

from __future__ import annotations

import json
import sys
from pathlib import Path

POLICY = "aws-posture-signals-v1"
PUBLIC_CIDRS = {"0.0.0.0/0", "::/0"}
ADMIN_PORTS = {22, 3389}


def _finding(signal_id: str, severity: str, signal_class: str, where: str, direction: str) -> dict:
    return {
        "id": signal_id,
        "severity": severity,
        "class": signal_class,
        "where": where,
        "safe_direction": direction,
    }


def _strings(value):
    if isinstance(value, str):
        return [value]
    if isinstance(value, list) and all(isinstance(item, str) for item in value):
        return value
    if value is None:
        return []
    return None


def _principal_star(principal) -> bool:
    if principal == "*":
        return True
    if not isinstance(principal, dict):
        return False
    for value in principal.values():
        if value == "*" or (isinstance(value, list) and "*" in value):
            return True
    return False


def _iam(document: dict) -> dict:
    statements = document.get("Statement")
    if isinstance(statements, dict):
        statements = [statements]
    if not isinstance(statements, list) or not statements:
        return {"policy": POLICY, "status": "incomplete", "findings": [], "reasons": ["IAM document has no Statement"], "uncertainties": []}
    findings = []
    uncertainties = []
    for index, statement in enumerate(statements, start=1):
        where = f"Statement[{index}]"
        if not isinstance(statement, dict):
            findings.append(_finding("statement_not_object", "medium", "policy-shape", where, "Replace the statement with an object before judging its privilege."))
            continue
        effect = statement.get("Effect")
        if effect != "Allow":
            continue
        actions = _strings(statement.get("Action"))
        resources = _strings(statement.get("Resource"))
        if actions is None or resources is None:
            findings.append(_finding("statement_shape", "medium", "policy-shape", where, "Action and Resource must be strings or lists of strings for this check."))
            continue
        has_condition = isinstance(statement.get("Condition"), dict) and bool(statement.get("Condition"))
        if any(item in {"*", "*:*"} for item in actions):
            findings.append(_finding("broad_action", "high", "least-privilege", where,
                                     "Replace Action * with the actions the workload uses. A broad allow is a smell, not a confirmed exploit."))
        elif any(item.endswith(":*") for item in actions):
            findings.append(_finding("service_wildcard", "medium", "least-privilege", where,
                                     "A service wildcard is broader than the call sites. Narrow it after checking the service authorization reference."))
        if any(item == "*" for item in resources):
            findings.append(_finding("unscoped_resource", "medium", "least-privilege", where,
                                     "Resource * is a review smell. Some AWS actions require it. Confirm against the service authorization reference before calling it a defect."))
        if _principal_star(statement.get("Principal")):
            severity = "medium" if has_condition else "high"
            direction = ("A condition is present. Confirm it is the intended account, organization or source boundary. This check does not evaluate the condition."
                         if has_condition else
                         "An Allow with Principal * trusts every principal. Add the intended account, organization or service principal.")
            findings.append(_finding("public_principal", severity, "trust-boundary", where, direction))
        if "NotAction" in statement:
            findings.append(_finding("notaction_allow", "medium", "least-privilege", where,
                                     "NotAction on Allow denies by omission and is easy to widen. List the actions that are actually required."))
    return {"policy": POLICY, "status": "ok", "findings": findings, "reasons": ["static smell test; not IAM Access Analyzer"], "uncertainties": uncertainties}


def _ports(rule: dict):
    if "port" in rule:
        port = rule.get("port")
        return port, port
    return rule.get("from_port", rule.get("FromPort")), rule.get("to_port", rule.get("ToPort"))


def _cidr(rule: dict):
    return rule.get("cidr") or rule.get("CidrIp") or rule.get("CidrIpv6")


def _expand_permissions(document: dict) -> list:
    if isinstance(document.get("rules"), list):
        return document["rules"]
    expanded = []
    for permission in document.get("IpPermissions") or []:
        if not isinstance(permission, dict):
            continue
        ranges = list(permission.get("IpRanges") or []) + list(permission.get("Ipv6Ranges") or [])
        for item in ranges:
            if not isinstance(item, dict):
                continue
            expanded.append({
                "protocol": permission.get("IpProtocol"),
                "from_port": permission.get("FromPort"),
                "to_port": permission.get("ToPort"),
                "cidr": item.get("CidrIp") or item.get("CidrIpv6"),
            })
    return expanded


def _security_group(document: dict) -> dict:
    rules = _expand_permissions(document)
    if not rules:
        return {"policy": POLICY, "status": "incomplete", "findings": [], "reasons": ["security group has no rules in the evidence"], "uncertainties": []}
    findings = []
    for index, rule in enumerate(rules, start=1):
        if not isinstance(rule, dict):
            continue
        cidr = _cidr(rule)
        if cidr not in PUBLIC_CIDRS:
            continue
        protocol = str(rule.get("protocol") or rule.get("IpProtocol") or "").lower()
        start, end = _ports(rule)
        where = f"rule[{index}]"
        all_ports = protocol in {"-1", "all"} or (start == 0 and end == 65535)
        admin = False
        web = False
        if isinstance(start, int) and isinstance(end, int):
            admin = any(start <= port <= end for port in ADMIN_PORTS)
            web = start == end and start in {80, 443}
        if all_ports or admin:
            findings.append(_finding("public_admin_exposure", "high", "network-exposure", where,
                                     "Remove 0.0.0.0/0 and ::/0 from administrative or all-port rules. Use a named network, a bastion boundary or a private path."))
        elif web:
            findings.append(_finding("public_web_listener", "info", "network-exposure", where,
                                     "A public web listener can be intentional. Confirm the application behind it is the one that should be reachable."))
        else:
            findings.append(_finding("public_cidr", "medium", "network-exposure", where,
                                     "A public CIDR is an exposure decision. Record why this port is reachable and who the caller is."))
    return {"policy": POLICY, "status": "ok", "findings": findings, "reasons": ["public CIDR smells only; private rules are not a proof of safety"], "uncertainties": []}


def _cves(finding: dict) -> list:
    found = []
    for item in finding.get("Vulnerabilities") or []:
        if isinstance(item, dict) and isinstance(item.get("Id"), str) and item["Id"].startswith("CVE-"):
            found.append(item["Id"])
    return found


def _asff(finding: dict) -> dict:
    if not isinstance(finding, dict) or not (finding.get("Id") or finding.get("Title")):
        return {"policy": POLICY, "status": "rejected", "findings": [], "reasons": ["ASFF evidence needs Id or Title"], "uncertainties": []}
    severity = finding.get("Severity") if isinstance(finding.get("Severity"), dict) else {}
    resources = []
    for resource in finding.get("Resources") or []:
        if isinstance(resource, dict) and isinstance(resource.get("Id"), str):
            resources.append(resource["Id"])
    compliance = finding.get("Compliance") if isinstance(finding.get("Compliance"), dict) else {}
    summary = {
        "id": "asff_finding",
        "severity": str(severity.get("Label") or "unknown").lower(),
        "class": "asff",
        "where": str(finding.get("Id") or finding.get("Title")),
        "safe_direction": "Keep the product severity. Map any CVE id with cve-cvss-exposure-map. Do not invent a remediation that the finding does not state.",
        "title": finding.get("Title"),
        "types": [item for item in (finding.get("Types") or []) if isinstance(item, str)],
        "compliance_status": compliance.get("Status"),
        "resources": resources,
        "cve_ids": _cves(finding),
    }
    uncertainties = []
    if not summary["cve_ids"]:
        uncertainties.append("no_cve_in_evidence")
    return {"policy": POLICY, "status": "ok", "findings": [summary], "reasons": ["ASFF fields copied from the supplied evidence"], "uncertainties": uncertainties}


def review(document: dict) -> dict:
    if not isinstance(document, dict):
        return {"policy": POLICY, "status": "rejected", "findings": [], "reasons": ["evidence must be an object"], "uncertainties": []}
    kind = document.get("kind")
    if kind == "iam-policy":
        body = document.get("document") or document.get("policy") or {}
        return _iam(body if isinstance(body, dict) else {})
    if kind == "security-group":
        return _security_group(document)
    if kind == "asff":
        body = document.get("finding") or {}
        return _asff(body if isinstance(body, dict) else {})
    return {"policy": POLICY, "status": "rejected", "findings": [], "reasons": ["kind must be iam-policy, security-group or asff"], "uncertainties": []}


def main(argv: list[str]) -> int:
    if len(argv) != 1:
        print("usage: review_aws_posture.py <evidence.json>", file=sys.stderr)
        return 2
    try:
        document = json.loads(Path(argv[0]).read_text(encoding="utf-8-sig"))
    except (OSError, json.JSONDecodeError) as exc:
        print(str(exc), file=sys.stderr)
        return 2
    result = review(document)
    json.dump(result, sys.stdout, indent=2, ensure_ascii=False)
    sys.stdout.write("\n")
    return 2 if result["status"] == "rejected" else 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
