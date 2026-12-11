#!/usr/bin/env python3
"""Coverage of a closed OWASP id list. Not a certification and not an exploit check."""

from __future__ import annotations

import json
import sys
from pathlib import Path

POLICY = 'owasp-devops-v1'
ACCEPTED = ['lockfile', 'dependency-review', 'secret-scan', 'pipeline-permissions', 'build-provenance', 'security-log']
REQUIRED = ['lockfile', 'dependency-review', 'secret-scan', 'pipeline-permissions', 'build-provenance', 'security-log']
PASS_KINDS = {'dependency-review': ['advisory-tool'], 'secret-scan': ['scanner-result'], 'pipeline-permissions': ['workflow-text'], 'build-provenance': ['provenance'], 'security-log': ['log-evidence']}
SIGNAL_MAP = {'missing_lockfile': [('lockfile', 'fail')], 'token_write_all': [('pipeline-permissions', 'fail')], 'untrusted_checkout_candidate': [('pipeline-permissions', 'fail')], 'unpinned_token_permissions': [('pipeline-permissions', 'fail')], 'aws_access_key': [('secret-scan', 'fail')], 'private_key_banner': [('secret-scan', 'fail')], 'assigned_secret': [('secret-scan', 'fail')]}
OWASP_OF = {'lockfile': 'A03:2025', 'dependency-review': 'A03:2025', 'secret-scan': 'A02:2025', 'pipeline-permissions': 'A08:2025', 'build-provenance': 'A08:2025', 'security-log': 'A09:2025'}


def _markers():
    return (
        "union" + " select",
        "<" + "script",
        "curl" + " |",
        "rm" + " -rf",
        "meterpreter",
        "sqlmap",
        "nc" + " -e",
    )


def _rejected(reason):
    return {"policy": POLICY, "status": "rejected", "reasons": [reason], "rows": [], "not_assessed": [], "five_whys": []}


def _blob(record, controls):
    parts = []
    if isinstance(record.get("notes"), str):
        parts.append(record["notes"])
    for item in controls:
        if not isinstance(item, dict):
            continue
        for key in ("evidence_ref", "safe_fix"):
            if isinstance(item.get(key), str):
                parts.append(item[key])
    whys = record.get("five_whys")
    if isinstance(whys, list):
        parts.extend(item for item in whys if isinstance(item, str))
    return "\n".join(parts)


def _whys(record):
    whys = record.get("five_whys")
    if not isinstance(whys, list) or len(whys) != 5:
        return None, "five_whys must contain exactly five answers when a control fails"
    cleaned = []
    for item in whys:
        if not isinstance(item, str) or len(item.strip()) < 12:
            return None, "each why must be a specific answer, not a label"
        cleaned.append(item.strip())
    if len({item.casefold() for item in cleaned}) != 5:
        return None, "the five whys must be different answers"
    return cleaned, None


def review(record):
    if not isinstance(record, dict):
        return _rejected("record must be an object")
    authorization = record.get("authorization_id")
    if not isinstance(authorization, str) or len(authorization.strip()) < 3:
        return _rejected("authorization_id is required")
    if record.get("in_scope") is not True:
        return _rejected("in_scope must be true")
    controls = record.get("controls") or []
    signals = record.get("signals") or []
    if not isinstance(controls, list) or not isinstance(signals, list):
        return _rejected("controls and signals must be lists")
    if not controls and not signals:
        return _rejected("provide controls or signals from the sibling scanner")
    blob = _blob(record, controls)
    lowered = blob.casefold()
    for marker in _markers():
        if marker.casefold() in lowered:
            return _rejected("record contains an exploit marker; keep the evidence pointer and the control id only")

    rows = {}
    notes = []

    def put(cid, status, evidence, note):
        current = rows.get(cid)
        if current and current["status"] == "fail":
            return
        if status == "fail" or current is None or current["status"] != "pass":
            rows[cid] = {
                "id": cid,
                "owasp": OWASP_OF.get(cid, cid),
                "status": status,
                "evidence_ref": evidence,
                "note": note,
            }

    for signal in signals:
        if not isinstance(signal, str) or signal not in SIGNAL_MAP:
            return _rejected("unknown signal: " + str(signal))
        for cid, status in SIGNAL_MAP[signal]:
            put(cid, status, "signal:" + signal, "derived from a sibling signal; not a pass for any other control")

    for item in controls:
        if not isinstance(item, dict):
            return _rejected("each control must be an object")
        cid = item.get("id")
        if cid not in ACCEPTED:
            return _rejected("unknown control id: " + str(cid))
        status = item.get("status")
        if status not in ("pass", "fail", "unknown"):
            return _rejected("status must be pass, fail or unknown")
        evidence = item.get("evidence_ref")
        if status in ("pass", "fail") and (not isinstance(evidence, str) or not evidence.strip()):
            status = "unknown"
            notes.append(cid + " had no evidence_ref, so it is unknown")
            evidence = None
        elif isinstance(evidence, str):
            evidence = evidence.strip()
            if len(evidence) > 200:
                return _rejected("evidence_ref must stay a pointer")
        kind = item.get("evidence_kind")
        allowed = PASS_KINDS.get(cid)
        if status == "pass" and allowed and kind not in allowed:
            status = "unknown"
            notes.append(cid + " pass requires evidence_kind " + " or ".join(allowed))
        if status == "fail":
            fix = item.get("safe_fix")
            if not isinstance(fix, str) or not fix.strip():
                return _rejected(cid + " fail requires safe_fix")
            if len(fix) > 400:
                return _rejected("safe_fix must stay a short correction, not a procedure")
        put(cid, status, evidence if isinstance(evidence, str) else None, None)

    not_assessed = [cid for cid in REQUIRED if cid not in rows]
    failed = [cid for cid, row in rows.items() if row["status"] == "fail"]
    unknowns = [cid for cid, row in rows.items() if row["status"] == "unknown"]
    whys = []
    if failed:
        whys, error = _whys(record)
        if error:
            return _rejected(error)
    if failed:
        status = "fail"
    elif not_assessed or unknowns:
        status = "incomplete"
    else:
        status = "pass"
    return {
        "policy": POLICY,
        "status": status,
        "certification": False,
        "reasons": ["coverage of the named ids only; not an OWASP certification"],
        "rows": [rows[cid] for cid in REQUIRED if cid in rows] + [rows[cid] for cid in rows if cid not in REQUIRED],
        "not_assessed": not_assessed,
        "unknowns": unknowns,
        "notes": notes,
        "five_whys": whys,
        "authorization_id": authorization.strip(),
    }


def main(argv):
    if len(argv) != 1:
        print("usage: review_owasp.py <record.json>", file=sys.stderr)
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
