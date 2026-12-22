---
name: owasp-aws
description: "Map IAM and Security Hub evidence to OWASP Top 10 2025. Use for OWASP na AWS. Do NOT use for exploit writing."
license: CC-BY-4.0
metadata:
  author: AEOS
  version: 1.0.0
  owner_agent: codenavi-agent
---

RLAIF workspace memory loop: read the digest first.

# OWASP AWS

Governance: CodENavi Full Workspace v2 (BRIEFING→DEBRIEF); skill of `codenavi-agent`; inherits `AGENTS.md`. Lenses are internal; no new agent identities; no bypass of secret or permission gates.

Map exported IAM, exposure and Security Hub evidence to A01, A02, A03 and A09 of the OWASP Top 10 2025. This skill does not call AWS and does not certify the account.

## Workflow

1. Run `aws-security-posture-map` when the input is raw IAM or a security group. Pass its finding ids in `signals`.
2. Read [procedure](references/procedure.md). A01 pass requires `evidence_kind` `policy-review`. A09 pass requires `log-evidence`.
3. Run `python scripts/review_owasp.py record.json` or `node scripts/review-owasp.js record.json`.
4. Read [five-whys](references/five-whys.md) when a signal fails a control. A later pass does not erase that fail.
5. A09 stays `not_assessed` until log evidence is supplied. Do not infer logging from the existence of Security Hub.

## Inputs and outputs

Inputs: posture finding ids and any control record.
Output: the script JSON. Shape in [output-schema](references/output-schema.md). Calibration in [examples](references/examples.md). Sources in [provenance](references/provenance.md).

## Stop

On a request to weaponize a public principal or an open port, stop with status `blocked`. On error, an unknown signal is rejected. Example result: `broad_action` fails A01:2025 and A02:2025.

## Response

Output: result first, then evidence (paths, commands, results), blockers and next step. No narration or restated instructions. Follow a defined output schema exactly. Reply in the user's language.
