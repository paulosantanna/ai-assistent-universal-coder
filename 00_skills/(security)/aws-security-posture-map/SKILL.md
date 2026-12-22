---
name: aws-security-posture-map
description: "Map IAM, network exposure and Security Hub evidence to AWS controls. Use for AWS posture. Do NOT use for architecture design or exploit writing."
license: CC-BY-4.0
metadata:
  author: AEOS
  version: 1.0.0
  owner_agent: codenavi-agent
---

RLAIF workspace memory loop: read the digest first.

# AWS Security Posture Map

Governance: CodENavi Full Workspace v2 (BRIEFING→DEBRIEF); skill of `codenavi-agent`; inherits `AGENTS.md`. Lenses are internal; no new agent identities; no bypass of secret or permission gates.

Map local IAM, security-group and Security Hub evidence to least-privilege and exposure smells. This skill does not call AWS and does not simulate IAM.

## Workflow

1. Confirm the JSON is from an account the user authorized. Do not paste access keys into the record. A key belongs to `git-appsec-quality` only as a redacted path, then rotation.
2. Set `kind` to `iam-policy`, `security-group` or `asff`. Run `python scripts/review_aws_posture.py evidence.json` or `node scripts/review-aws-posture.js evidence.json`. Read [procedure](references/procedure.md) before treating `Resource *` as a defect.
3. Keep incomplete and rejected results. An empty `Statement` is incomplete, not least privilege.
4. Read [five-whys](references/five-whys.md) when `broad_action` or `public_admin_exposure` is high, or when the same policy is attached to more than one role.
5. Copy CVE ids from ASFF into `cve-cvss-exposure-map`. Do not rescore them here. Account design stays with `aws-advisor`.

## Inputs and outputs

Inputs: one evidence object.
Output: the script JSON. Shape in [output-schema](references/output-schema.md). Calibration in [examples](references/examples.md). Sources in [provenance](references/provenance.md).

## Stop

On a request to weaponize a public principal or an open administrative port, stop with status `blocked`. On error, do not invent a condition that would make the allow safe. Example result: `broad_action` when an Allow statement sets Action to `*`.

## Response

Output: result first, then evidence (paths, commands, results), blockers and next step. No narration or restated instructions. Follow a defined output schema exactly. Reply in the user's language.
