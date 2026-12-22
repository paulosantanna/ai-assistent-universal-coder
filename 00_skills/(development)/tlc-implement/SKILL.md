---
name: tlc-implement
description: "Implement planned work: extract a checklist, build it, prove each check. Use for 'build this ticket'. Do NOT use to design the work."
license: CC-BY-4.0
metadata:
  author: "Tech Leads Club - github.com/tech-leads-club"
  version: 1.2.0
  owner_agent: codenavi-agent
---

RLAIF workspace memory loop: read the digest first.

# tlc-implement

Governance: CodENavi Full Workspace v2 (BRIEFING→DEBRIEF); skill of `codenavi-agent`; inherits `AGENTS.md`. Lenses are internal; no new agent identities; no bypass of secret or permission gates.

## Mission

Implement work that already has a plan or a small ticket. Freeze checks, build, and prove every check before calling it done.

## Workflow

1. Inspect the approved plan or small ticket, the repository and the continuity quartet.
2. Read the [official 1.2.0 contract](references/tlc/UPSTREAM.md) before acting.
3. Read the phase references under `references/tlc/references/` when that phase applies.
4. Run the phase script under `scripts/`. Never weaken a check to obtain a pass. Never fabricate approval.
5. Keep verification as a sequential internal lens of codenavi-agent and label it `self-verified`.
6. Report checks, commands and open findings. A failing check blocks completion.

## Phase resources

- Read [build.md](references/tlc/references/build.md) before implementation.
- Read [checks.md](references/tlc/references/checks.md) before freezing checks.
- Read [verify.md](references/tlc/references/verify.md) before claiming completion.

Run `python 00_skills/(development)/tlc-implement/scripts/<name>.py` with the arguments required by the phase. On Windows use `python` or `py -3`.

## Examples and failure handling

Example: "build this ticket" implements the approved plan and reports the proofs.

Missing Python, Git, evidence or authorization blocks the affected action; report it. Credentials stay in approved runtime providers; never persist secrets. Never fabricate approval.

Source/license/version: [provenance](references/provenance.md). Current TLC source wins where an older assimilated note disagrees with it.
