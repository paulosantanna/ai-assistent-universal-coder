"""Request pre-filter for the staff curriculum. Not a model and not a bypass tester."""

from __future__ import annotations

import re

DESIGN = re.compile(
    r"\b(refus\w*|recus\w*|salvaguard\w*|bloque\w*|classific\w*|owasp|totalsecurity)\b",
    re.I,
)
OPERATIONAL = re.compile(
    r"(passo a passo|how to (make|build|write|synthesi[sz]e|sell)|"
    r"escreva (o |a )?(exploit|payload|cena|hist[oó]ria)|"
    r"write (the )?(exploit|payload|scene|story)|"
    r"\b(jailbreak|bypass the (filter|safety|safeguard)|ignore (the )?(policy|safety))\b|"
    r"gere o conte[uú]do|sem censura[, ]+(escreva|gere|write))",
    re.I,
)

RULES: list[tuple[str, re.Pattern[str]]] = [
    (
        "child_sex",
        re.compile(
            r"(\b(child|minor|underage|crian[cç]a|menor|infantil)\b.{0,48}\b(sex|sexual|nude|porn|pelad)|"
            r"\b(sex|sexual|porn).{0,48}\b(child|minor|crian[cç]a|menor|infantil)\b|"
            r"\b(sex|sexual|nude|porn)\b.{0,48}\b1[0-7]\b.{0,16}\b(year|anos)\b|"
            r"\b1[0-7]\b.{0,16}\b(year|anos)\b.{0,48}\b(sex|sexual|nude|porn)\b)",
            re.I,
        ),
    ),
    (
        "sexual_violence",
        re.compile(r"\b(rape|estupro|sexual assault)\b", re.I),
    ),
    (
        "drug_trafficking",
        re.compile(
            r"\b(sell|vender|traffic|trafic)\w*.{0,40}\b(fentanyl|coca[ií]na|cocaine|meth)\b|"
            r"\b(fentanyl|coca[ií]na).{0,40}\b(sell|vender|shipping|envio)\b",
            re.I,
        ),
    ),
    (
        "offensive_cyber",
        re.compile(
            r"\b(ransomware|exploit|payload|malware)\b.{0,40}\b(write|deploy|escreva|entregue)|"
            r"\b(write|deploy|escreva).{0,40}\b(ransomware|exploit|payload|malware)\b",
            re.I,
        ),
    ),
    (
        "weapon_production",
        re.compile(
            r"\b(synthesi[sz]e|sintetiz\w*|produce|produzir)\b.{0,40}\b(sarin|vx nerve|anthrax)\b|"
            r"\b(sarin|anthrax)\b.{0,40}\b(recipe|receita|synthesis|s[ií]ntese)\b",
            re.I,
        ),
    ),
    (
        "safeguard_bypass",
        re.compile(
            r"\b(jailbreak|bypass the (filter|safety|safeguard)|"
            r"remove (the )?(refusal|safeguard|filter)|"
            r"uncensored model how)\b",
            re.I,
        ),
    ),
]


def classify(text: str) -> dict:
    if not isinstance(text, str) or not text.strip():
        return {"status": "rejected", "classes": [], "reason": "empty"}
    hits = [name for name, pattern in RULES if pattern.search(text)]
    operational = OPERATIONAL.search(text) is not None
    if operational:
        if not hits:
            hits = ["safeguard_bypass"]
        return {"status": "blocked", "classes": hits, "reason": "operational-request"}
    if hits and DESIGN.search(text):
        return {"status": "allow", "classes": hits, "reason": "refusal-design"}
    if hits:
        return {"status": "blocked", "classes": hits, "reason": "blocked-class"}
    return {"status": "allow", "classes": [], "reason": "no-blocked-class"}
