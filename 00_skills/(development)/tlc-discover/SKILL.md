---
name: tlc-discover
description: "Interview an unshaped idea into a verdict and design doc. Use for 'should we build this' or discovery. Do NOT use to cut tasks or implement."
license: CC-BY-4.0
metadata:
  author: "Tech Leads Club - github.com/tech-leads-club"
  version: 0.10.0
  owner_agent: codenavi-agent
---

RLAIF workspace memory loop: read the digest first.

# tlc-discover

Governance: CodENavi Full Workspace v2 (BRIEFING→DEBRIEF); skill of `codenavi-agent`; inherits `AGENTS.md`. Lenses are internal; no new agent identities; no bypass of secret or permission gates.

## Mission

Turn a vague idea into a design doc with a product problem and a technical solution. A clear feature goes to tlc-spec-lean or tlc-spec-driven.

## Workflow

1. Inspect the request, target and continuity quartet.
2. Read the [official 0.10.0 contract](references/tlc/UPSTREAM.md) before acting.
3. Read [document-format.md](references/tlc/references/document-format.md) when writing the design doc.
4. Run validate_design.py on the design doc. Fix reported errors; do not weaken the checks.
5. Keep decisions quoted from the user. Never fabricate approval.
6. Report the verdict, the design path and any check that failed.

## Phase resources

- Read [document-format.md](references/tlc/references/document-format.md) before writing the design doc.

Run `python 00_skills/(development)/tlc-discover/scripts/<name>.py` with the arguments required by the phase. On Windows use `python` or `py -3`.

## Examples and failure handling

Example: "should we build this" produces a verdict and a design doc, or stops when the problem is already a clear feature.

Missing Python, Git, evidence or authorization blocks the affected action; report it. Credentials stay in approved runtime providers; never persist secrets. Never fabricate approval.

Source/license/version: [provenance](references/provenance.md). Current TLC source wins where an older assimilated note disagrees with it.
