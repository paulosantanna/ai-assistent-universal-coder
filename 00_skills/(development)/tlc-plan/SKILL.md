---
name: tlc-plan
description: "Turn a decided PRD or design doc into tasks with observable criteria. Use for task cutting. Do NOT use for discovery or implementation."
license: CC-BY-4.0
metadata:
  author: "Tech Leads Club - github.com/tech-leads-club"
  version: 1.1.1
  owner_agent: codenavi-agent
---

RLAIF workspace memory loop: read the digest first.

# tlc-plan

Governance: CodENavi Full Workspace v2 (BRIEFING→DEBRIEF); skill of `codenavi-agent`; inherits `AGENTS.md`. Lenses are internal; no new agent identities; no bypass of secret or permission gates.

## Mission

Ask until no product decision is left to the builder, then write one plan a human can approve. Do not invent a task count and do not invent criteria.

## Workflow

1. Inspect the decided source, the repository and the continuity quartet.
2. Read the [official 1.1.1 contract](references/tlc/UPSTREAM.md) before acting.
3. Read [plan.md](references/tlc/references/plan.md) before presenting the plan.
4. Run validate_plan.py before asking for approval. Never fabricate approval.
5. Hand implementation to tlc-implement or tlc-spec-driven. This skill does not build the change.

## Phase resources

- Read [plan.md](references/tlc/references/plan.md) before presenting a plan.

Run `python 00_skills/(development)/tlc-plan/scripts/<name>.py` with the arguments required by the phase. On Windows use `python` or `py -3`.

## Examples and failure handling

Example: "cut this PRD into tasks" writes the plan and stops before implementation.

Missing Python, Git, evidence or authorization blocks the affected action; report it. Credentials stay in approved runtime providers; never persist secrets. Never fabricate approval.

Source/license/version: [provenance](references/provenance.md). Current TLC source wins where an older assimilated note disagrees with it.
