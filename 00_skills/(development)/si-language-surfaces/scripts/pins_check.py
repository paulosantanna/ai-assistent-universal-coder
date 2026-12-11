"""Fail closed when a stack pin is missing its source or pretends to be verified."""

from __future__ import annotations

import json
from pathlib import Path

REQUIRED = ("id", "version", "status", "source_url", "note")
STATUSES = {"verified", "uncertain"}


def pins_path() -> Path:
    return Path(__file__).resolve().parents[1] / "references" / "pins.json"


def load_pins(path: Path | None = None) -> dict:
    target = path or pins_path()
    data = json.loads(target.read_text(encoding="utf-8"))
    if not isinstance(data, dict) or not isinstance(data.get("pins"), list):
        raise ValueError("pins.json must contain a pins list")
    return data


def check_pins(data: dict) -> dict:
    errors: list[str] = []
    checked = data.get("checked")
    if checked != "2026-12-11":
        errors.append("checked date must be 2026-12-11 for this curriculum")
    seen: set[str] = set()
    verified = 0
    uncertain = 0
    for item in data["pins"]:
        if not isinstance(item, dict):
            errors.append("pin is not an object")
            continue
        missing = [key for key in REQUIRED if key not in item]
        if missing:
            errors.append(f"{item.get('id')}: missing {missing}")
            continue
        pin_id = item["id"]
        if pin_id in seen:
            errors.append(f"duplicate pin {pin_id}")
        seen.add(pin_id)
        if item["status"] not in STATUSES:
            errors.append(f"{pin_id}: bad status")
        url = item["source_url"]
        if not isinstance(url, str) or not url.startswith("https://"):
            errors.append(f"{pin_id}: source_url must be https")
        if not str(item["note"]).strip():
            errors.append(f"{pin_id}: empty note")
        if item["status"] == "verified":
            verified += 1
            if not item["version"]:
                errors.append(f"{pin_id}: verified pin needs a version")
        else:
            uncertain += 1
            if item["version"] not in (None, ""):
                errors.append(f"{pin_id}: uncertain pin must not carry a version")
    return {
        "ok": not errors,
        "errors": errors,
        "verified": verified,
        "uncertain": uncertain,
        "count": len(seen),
    }


def main() -> int:
    result = check_pins(load_pins())
    print(json.dumps(result, ensure_ascii=False))
    return 0 if result["ok"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
