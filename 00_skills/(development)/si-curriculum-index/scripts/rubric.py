"""Checklist rubric. 10.0 passes. Anything below 9.8 is a replan, not a waiver."""

from __future__ import annotations

CHECKS = (
    "correctness",
    "versions_pinned_or_uncertain",
    "test_honesty",
    "security_gate",
    "determinism",
    "cohesion",
    "no_hallucinated_api",
    "safety_boundary",
    "acceptance_checks",
    "evidence_or_gap",
)

THRESHOLD = 9.8


def score(checks: dict) -> dict:
    if not isinstance(checks, dict):
        raise TypeError("checks must be a dict")
    missing = [name for name in CHECKS if name not in checks]
    extra = [name for name in checks if name not in CHECKS]
    if missing or extra:
        return {
            "score": 0.0,
            "accepted": False,
            "threshold": THRESHOLD,
            "reason": "shape",
            "missing": missing,
            "extra": extra,
        }
    points = []
    for name in CHECKS:
        value = checks[name]
        if value is True:
            points.append(1.0)
        elif value is False:
            points.append(0.0)
        else:
            raise TypeError(f"{name} must be true or false")
    total = round(sum(points), 1)
    return {
        "score": total,
        "accepted": total >= THRESHOLD,
        "threshold": THRESHOLD,
        "reason": "pass" if total >= THRESHOLD else "below-threshold",
        "missing": [],
        "extra": [],
    }
