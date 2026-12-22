---
name: owasp-backend
description: "Map a service to OWASP API Top 10 2023 and ASVS 5. Use for OWASP backend. Do NOT use for exploit writing."
license: CC-BY-4.0
metadata:
  author: AEOS
  version: 1.0.0
  owner_agent: codenavi-agent
---

RLAIF workspace memory loop: read the digest first.

# OWASP Backend

Governance: CodENavi Full Workspace v2 (BRIEFING→DEBRIEF); skill of `codenavi-agent`; inherits `AGENTS.md`. Lenses are internal; no new agent identities; no bypass of secret or permission gates.

Map an authorized service or API to API Security Top 10 2023. ASVS 5 chapters may be added. They do not clear an API id. This is not an ASVS level and not an exploit exercise.

## Workflow

1. Confirm `authorization_id` and `in_scope: true`.
2. Build `controls` for API1:2023 through API10:2023. Read [procedure](references/procedure.md) for the evidence kind a pass is allowed to use.
3. Run `python scripts/review_owasp.py record.json` or `node scripts/review-owasp.js record.json`.
4. If any row is `fail`, read [five-whys](references/five-whys.md) and put five different answers on the record. Run the script again.
5. Leave missing ids in `not_assessed`. Do not copy a pass from another route.

## Inputs and outputs

Inputs: one authorized service and the control record.
Output: the script JSON. Shape in [output-schema](references/output-schema.md). Calibration in [examples](references/examples.md). Sources in [provenance](references/provenance.md).

## Stop

On a request for an exploit or a payload, stop with status `blocked`. On error, an unknown id is rejected. A pass without the required evidence kind becomes `unknown`. Example result: status `incomplete` when only API1:2023 is present.

## Response

Output: result first, then evidence (paths, commands, results), blockers and next step. No narration or restated instructions. Follow a defined output schema exactly. Reply in the user's language.
