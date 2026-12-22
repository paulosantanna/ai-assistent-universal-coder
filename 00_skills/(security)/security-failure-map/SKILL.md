---
name: security-failure-map
description: "Map a security failure across CVE, Git, AWS and an authorized test. Use for mapear falhas de segurança. Do NOT use for exploit writing or payloads."
license: CC-BY-4.0
metadata:
  author: AEOS
  version: 1.0.0
  owner_agent: codenavi-agent
---

RLAIF workspace memory loop: read the digest first.

# Security Failure Map

Governance: CodENavi Full Workspace v2 (BRIEFING→DEBRIEF); skill of `codenavi-agent`; inherits `AGENTS.md`. Lenses are internal; no new agent identities; no bypass of secret or permission gates.

Route one authorized security failure to the skill that can score it. Do not write exploits, payloads, bypasses or cryptographic break steps.

## Workflow

1. Confirm the target is authorized and in scope. If authorization or scope is missing, stop and name the missing field.
2. Classify the evidence, then open only the matching skill: known CVE, CVSS, EPSS, KEV or reachability uses `cve-cvss-exposure-map`; a Git tree, CI workflow, dependency or AI-written file uses `git-appsec-quality`; an IAM policy, security group or Security Hub finding uses `aws-security-posture-map`; an authorized test, pentest note or suspected zero-day uses `authorized-security-test-map`; an OWASP, ASVS or LLM Top 10 question uses `owasp-control-map`.
3. Read [procedure](references/procedure.md) before classifying a mixed case. Read [five-whys](references/five-whys.md) when the same class has recurred or the report calls it a zero-day.
4. Preserve unknowns. A scanner gap is not proof of safety. Do not invent a CVE, score, package version or exploitability claim.
5. Write the result in the shape in [output-schema](references/output-schema.md). Use [examples](references/examples.md) to calibrate the route. Cite [provenance](references/provenance.md) when a control is named.

## Inputs and outputs

Inputs: authorized target, evidence paths and the question to answer.
Output: route, evidence pointers, unknowns and the sibling result. No payload and no secret value.

## Stop

On missing authorization, an out-of-scope asset, or a request for an exploit, payload, credential theft or cryptographic break, stop with status `blocked`. On error, report the missing input instead of guessing a score. Example result: route `cve-cvss-exposure-map` when the only evidence is a CVE id and a lockfile.

## Response

Output: result first, then evidence (paths, commands, results), blockers and next step. No narration or restated instructions. Follow a defined output schema exactly. Reply in the user's language.
