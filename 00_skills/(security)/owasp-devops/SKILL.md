---
name: owasp-devops
description: "Map a pipeline to OWASP Top 10 2025 supply chain and integrity. Use for OWASP DevOps. Do NOT use for exploit writing."
license: CC-BY-4.0
metadata:
  author: AEOS
  version: 1.0.0
  owner_agent: codenavi-agent
---

RLAIF workspace memory loop: read the digest first.

# OWASP DevOps

Governance: CodENavi Full Workspace v2 (BRIEFING→DEBRIEF); skill of `codenavi-agent`; inherits `AGENTS.md`. Lenses are internal; no new agent identities; no bypass of secret or permission gates.

Map an authorized pipeline to six workspace controls. Each control cites a Top 10 2025 id. ASVS 5 does not score CI/CD. A git signal can fail a control. It cannot pass the others.

## Workflow

1. Confirm the repository or pipeline is authorized.
2. Read [procedure](references/procedure.md). Assess lockfile, dependency-review, secret-scan, pipeline-permissions, build-provenance and security-log.
3. Optional: pass finding ids from `git-appsec-quality` in `signals`. Run `python scripts/review_owasp.py record.json` or `node scripts/review-owasp.js record.json`.
4. Read [five-whys](references/five-whys.md) when a control fails. A provenance pass requires `evidence_kind` `provenance`.
5. Keep `not_assessed`. Do not call the pipeline ASVS L1.

## Inputs and outputs

Inputs: pipeline evidence and, when present, git signals.
Output: the script JSON. Shape in [output-schema](references/output-schema.md). Calibration in [examples](references/examples.md). Sources in [provenance](references/provenance.md).

## Stop

On a request to weaken a workflow so the check passes, stop with status `blocked`. On error, an unknown signal is rejected. Example result: `missing_lockfile` fails `lockfile` and leaves the other controls unassessed.

## Response

Output: result first, then evidence (paths, commands, results), blockers and next step. No narration or restated instructions. Follow a defined output schema exactly. Reply in the user's language.
