"""The diagram inventory must stay mapped onto skill folders that exist."""

from __future__ import annotations

import json
from pathlib import Path

PACKAGE = Path(__file__).resolve().parents[1]
DEVELOPMENT = PACKAGE.parent


def load_diagram() -> dict:
    return json.loads((PACKAGE / "references" / "diagram.json").read_text(encoding="utf-8"))


def check_coverage(diagram: dict | None = None) -> dict:
    data = diagram if diagram is not None else load_diagram()
    errors: list[str] = []
    items = data.get("items")
    chrome = data.get("chrome")
    if not isinstance(items, list) or len(items) != 38:
        errors.append("expected 38 labeled pills")
    if not isinstance(chrome, list) or len(chrome) < 5:
        errors.append("chrome inventory is incomplete")
    skills: set[str] = set()
    ids: set[str] = set()
    if isinstance(items, list):
        for item in items:
            pin = item.get("id")
            skill = item.get("skill")
            if not pin or pin in ids:
                errors.append(f"bad id {pin}")
            ids.add(pin)
            if not skill or not skill.startswith("si-"):
                errors.append(f"{pin}: skill")
            else:
                skills.add(skill)
                folder = DEVELOPMENT / skill / "SKILL.md"
                if not folder.is_file():
                    errors.append(f"{pin}: missing {skill}")
            if not item.get("label") or not item.get("layer"):
                errors.append(f"{pin}: label")
    gaps = data.get("gaps")
    if not isinstance(gaps, list) or len(gaps) < 8:
        errors.append("gaps must be explicit")
    return {"ok": not errors, "errors": errors, "skills": sorted(skills), "items": len(ids)}


def main() -> int:
    result = check_coverage()
    print(json.dumps({"ok": result["ok"], "errors": result["errors"], "skills": result["skills"]}))
    return 0 if result["ok"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
