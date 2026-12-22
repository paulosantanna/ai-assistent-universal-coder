---
name: owasp-control-map
description: "Route an OWASP review to backend, frontend, DevOps, AI or AWS. Use for revisão OWASP. Do NOT use for exploit writing."
license: CC-BY-4.0
metadata:
  author: AEOS
  version: 1.0.0
  owner_agent: codenavi-agent
---

RLAIF workspace memory loop: read the digest first.

# OWASP Control Map

Governance: CodENavi Full Workspace v2 (BRIEFING→DEBRIEF); skill of `codenavi-agent`; inherits `AGENTS.md`. Lenses are internal; no new agent identities; no bypass of secret or permission gates.

Route an authorized review to the OWASP list that matches the surface. A covered id is not a certification. Do not write exploits, payloads or jailbreaks.

## Workflow

1. Confirm authorization and scope. If either is missing, stop.
2. Open one skill: a service or API uses `owasp-backend`; a browser UI uses `owasp-frontend`; a pipeline, lockfile or build uses `owasp-devops`; an LLM, RAG or tool-calling feature uses `owasp-ai`; IAM, a security group or Security Hub uses `owasp-aws`.
3. Read [procedure](references/procedure.md) when two surfaces appear in one request. Read [five-whys](references/five-whys.md) when any control fails.
4. Keep every id that was not assessed. Do not turn a quiet scanner into a pass. Do not invent an ASVS level.
5. Write the result in the shape in [output-schema](references/output-schema.md). Calibrate with [examples](references/examples.md). Cite [provenance](references/provenance.md) for the list year.

## Inputs and outputs

Inputs: authorized asset and the surface the user named.
Output: the route and the sibling coverage object. `certification` stays false.

## Stop

On an exploit, payload, jailbreak or cryptographic break, stop with status `blocked`. On error, name the missing surface instead of guessing a level. Example result: route `owasp-backend` when the asset is an API.

## Response

Output: result first, then evidence (paths, commands, results), blockers and next step. No narration or restated instructions. Follow a defined output schema exactly. Reply in the user's language.
