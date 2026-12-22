---
name: authorized-security-test-map
description: "Map an authorized security test to evidence, CVSS and five whys. Use for pentest findings. Do NOT use for exploits, payloads or unauthorized access."
license: CC-BY-4.0
metadata:
  author: AEOS
  version: 1.0.0
  owner_agent: codenavi-agent
---

RLAIF workspace memory loop: read the digest first.

# Authorized Security Test Map

Governance: CodENavi Full Workspace v2 (BRIEFING→DEBRIEF); skill of `codenavi-agent`; inherits `AGENTS.md`. Lenses are internal; no new agent identities; no bypass of secret or permission gates.

Turn an authorized test note into a finding record: scope, weakness class, evidence pointer, impact, falsifier, safe fix and five whys. Refuse exploit text and anything outside the written scope.

## Workflow

1. Require `authorization_id` and `in_scope: true`. If either is missing, stop. Do not "continue because the host answered".
2. Build the record described in [procedure](references/procedure.md). Run `python scripts/review_finding.py finding.json` or `node scripts/review-finding.js finding.json`.
3. If the script rejects an exploit marker, rewrite the record as a pointer and an impact class. Do not keep the rejected sentence in the ticket.
4. Read [five-whys](references/five-whys.md) and make the five answers different. A repeated sentence is a rejected record.
5. When `weakness_class` is `known-cve`, the next skill is `cve-cvss-exposure-map`. This script does not rescore CVSS. A suspected zero-day stays `unknown-weakness` until the definition and the evidence are both stated.

## Inputs and outputs

Inputs: rules of engagement id, in-scope asset, and notes that contain no payload.
Output: the script JSON. Shape in [output-schema](references/output-schema.md). Calibration in [examples](references/examples.md). Sources in [provenance](references/provenance.md).

## Stop

On an out-of-scope host, a missing authorization, or a request for a payload, a bypass or a cryptographic break, stop with status `blocked`. On error, a short or duplicate why is rejected, not padded. Example result: status `accepted` with `next_skill` null for an `authz-gap`.

## Response

Output: result first, then evidence (paths, commands, results), blockers and next step. No narration or restated instructions. Follow a defined output schema exactly. Reply in the user's language.
