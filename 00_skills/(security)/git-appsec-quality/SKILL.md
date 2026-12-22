---
name: git-appsec-quality
description: "Review Git and application security quality, including AI-written code. Use for repo security quality. Do NOT use for exploit writing or AWS review."
license: CC-BY-4.0
metadata:
  author: AEOS
  version: 1.0.0
  owner_agent: codenavi-agent
---

RLAIF workspace memory loop: read the digest first.

# Git Application Security Quality

Governance: CodENavi Full Workspace v2 (BRIEFING→DEBRIEF); skill of `codenavi-agent`; inherits `AGENTS.md`. Lenses are internal; no new agent identities; no bypass of secret or permission gates.

Review an authorized working tree for defensive smells: credential material, unsafe parsers, weak cryptographic APIs, CI token scope, missing lockfiles and AI-written files. A smell is not a confirmed exploit.

## Workflow

1. Confirm the directory is a repository the user authorized. Do not scan a path outside that root, and do not follow a symlink that leaves it.
2. Run `python scripts/review_git_signals.py <directory>` or `node scripts/review-git-signals.js <directory>`. Read [procedure](references/procedure.md) for the signal classes and the safe direction attached to each one.
3. If a finding class is `credential_material`, record path and line only. Do not print, copy or repeat the value. Rotation happens in the runtime secret provider.
4. Read [five-whys](references/five-whys.md) when a high signal sits in a file marked as generated, or when the same signal appears in more than one file.
5. Hand a known CVE id to `cve-cvss-exposure-map`. Hand account JSON to `aws-security-posture-map`. This skill does not review an AWS account.

## Inputs and outputs

Inputs: one authorized directory.
Output: the script JSON. The shape is in [output-schema](references/output-schema.md). Calibrate with [examples](references/examples.md). Sources are in [provenance](references/provenance.md).

## Stop

On a request to weaponize a smell, or to turn TLS verification off so a test passes, stop with status `blocked`. On error, a file that cannot be decoded is `file_unreadable`, not a pass. Example result: `tls_verify_disabled` when a line assigns `verify` to false.

## Response

Output: result first, then evidence (paths, commands, results), blockers and next step. No narration or restated instructions. Follow a defined output schema exactly. Reply in the user's language.
