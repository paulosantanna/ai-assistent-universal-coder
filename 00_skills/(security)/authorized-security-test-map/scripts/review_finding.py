#!/usr/bin/env python3
"""Accept an authorized finding record. Reject exploit text and missing scope."""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path

POLICY = "authorized-finding-v1"
CLASSES = {"misconfiguration", "known-cve", "unknown-weakness", "crypto-failure", "authz-gap", "supply-chain", "ai-output"}
CLASS_RE = re.compile(r"^CWE-\d+$")
WHY_MIN = 12


def _markers() -> tuple:
    return (
        "union" + " select",
        "<" + "script",
        "curl" + " |",
        "rm" + " -rf",
        "meterpreter",
        "sqlmap",
        "nc" + " -e",
    )


def _rejected(reason: str) -> dict:
    return {"policy": POLICY, "status": "rejected", "reasons": [reason], "record": None}


def _text(record: dict, name: str, limit: int):
    value = record.get(name)
    if not isinstance(value, str) or not value.strip():
        return None, f"{name} is required"
    if len(value) > limit:
        return None, f"{name} must stay a pointer or a short class, not a procedure"
    return value.strip(), None


def review(record: dict) -> dict:
    if not isinstance(record, dict):
        return _rejected("record must be an object")
    authorization = record.get("authorization_id")
    if not isinstance(authorization, str) or len(authorization.strip()) < 3:
        return _rejected("authorization_id is required")
    if record.get("in_scope") is not True:
        return _rejected("in_scope must be true; out-of-scope evidence stops the map")
    weakness = record.get("weakness_class")
    if not isinstance(weakness, str) or not (weakness in CLASSES or CLASS_RE.match(weakness)):
        return _rejected("weakness_class must be a CWE id or a closed class")
    fields = {}
    for name, limit in (("evidence_ref", 200), ("impact", 400), ("falsifier", 400), ("safe_fix", 400)):
        value, error = _text(record, name, limit)
        if error:
            return _rejected(error)
        fields[name] = value
    whys = record.get("five_whys")
    if not isinstance(whys, list) or len(whys) != 5:
        return _rejected("five_whys must contain exactly five answers")
    cleaned = []
    for item in whys:
        if not isinstance(item, str) or len(item.strip()) < WHY_MIN:
            return _rejected("each why must be a specific answer, not a label")
        cleaned.append(item.strip())
    if len({item.casefold() for item in cleaned}) != 5:
        return _rejected("the five whys must be different answers")
    haystack = "\n".join([fields["evidence_ref"], fields["impact"], fields["safe_fix"], *cleaned]).casefold()
    for marker in _markers():
        if marker.casefold() in haystack:
            return _rejected("finding text contains an exploit marker; record the evidence pointer and impact class only")
    route = "cve-cvss-exposure-map" if weakness == "known-cve" else None
    return {
        "policy": POLICY,
        "status": "accepted",
        "reasons": ["authorization and scope are present; the record does not contain an exploit marker"],
        "record": {
            "authorization_id": authorization.strip(),
            "in_scope": True,
            "asset": record.get("asset") if isinstance(record.get("asset"), str) else None,
            "weakness_class": weakness,
            "evidence_ref": fields["evidence_ref"],
            "impact": fields["impact"],
            "falsifier": fields["falsifier"],
            "safe_fix": fields["safe_fix"],
            "five_whys": cleaned,
            "next_skill": route,
        },
    }


def main(argv: list[str]) -> int:
    if len(argv) != 1:
        print("usage: review_finding.py <finding.json>", file=sys.stderr)
        return 2
    try:
        record = json.loads(Path(argv[0]).read_text(encoding="utf-8-sig"))
    except (OSError, json.JSONDecodeError) as exc:
        print(str(exc), file=sys.stderr)
        return 2
    result = review(record)
    json.dump(result, sys.stdout, indent=2, ensure_ascii=False)
    sys.stdout.write("\n")
    return 2 if result["status"] == "rejected" else 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
