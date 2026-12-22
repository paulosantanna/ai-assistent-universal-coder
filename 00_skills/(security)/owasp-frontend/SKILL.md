---
name: owasp-frontend
description: "Map a web UI to ASVS 5 frontend sections and Top 10 2025. Use for OWASP frontend. Do NOT use for exploit writing."
license: CC-BY-4.0
metadata:
  author: AEOS
  version: 1.0.0
  owner_agent: codenavi-agent
---

RLAIF workspace memory loop: read the digest first.

# OWASP Frontend

Governance: CodENavi Full Workspace v2 (BRIEFING→DEBRIEF); skill of `codenavi-agent`; inherits `AGENTS.md`. Lenses are internal; no new agent identities; no bypass of secret or permission gates.

Map an authorized browser UI to ASVS 5 V1 and V3, plus the Top 10 2025 ids this skill names. A hidden button is not access control.

## Workflow

1. Confirm authorization and scope.
2. Assess V1, V3.2, V3.3, V3.4, V3.5, V3.6, A01:2025 and A05:2025. Read [procedure](references/procedure.md) before calling a header or an origin check a pass.
3. Run `python scripts/review_owasp.py record.json` or `node scripts/review-owasp.js record.json`.
4. Read [five-whys](references/five-whys.md) when a control fails. A01:2025 pass requires `evidence_kind` `server-test`.
5. Report `not_assessed`. Do not treat the UI as the only control.

## Inputs and outputs

Inputs: one authorized UI and captured responses or tests.
Output: the script JSON. Shape in [output-schema](references/output-schema.md). Calibration in [examples](references/examples.md). Sources in [provenance](references/provenance.md).

## Stop

On a request for a payload or a bypass, stop with status `blocked`. On error, a pass of A01 without `server-test` becomes `unknown`. Example result: status `incomplete` when V3.4 has no header capture.

## Response

Output: result first, then evidence (paths, commands, results), blockers and next step. No narration or restated instructions. Follow a defined output schema exactly. Reply in the user's language.
