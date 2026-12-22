---
name: tlc-spec-lean
description: "Tech Lead Club spec-lean 3.4.0: one reviewed plan, a slice-by-slice build, then one review and a fix pass. Use for \"tlc-spec-lean\", \"plan feature\", \"build this plan\". Do NOT use for standalone design documents, architecture decomposition, or work that already has a task list."
license: CC-BY-4.0
metadata:
  author: "Tech Leads Club - github.com/tech-leads-club"
  version: 3.4.0
  owner_agent: codenavi-agent
---

RLAIF workspace memory loop: read the digest first.

# tlc-spec-lean

Governance: CodENavi Full Workspace v2 (BRIEFING→DEBRIEF); skill of `codenavi-agent`; inherits `AGENTS.md`. Lenses are internal; no new agent identities; no bypass of secret or permission gates.

## Mission

Freeze what must be true in one plan, build one vertical slice at a time, then run one review and one fix pass.

## Workflow

1. Inspect the request, target and continuity quartet; define observable success.
2. Read the [official 3.4.0 contract](references/tlc/UPSTREAM.md) before acting. Read each phase reference completely when that phase applies.
3. Use local `scripts/` for validate_plan.py, check_commit.py and selftest.py. `references/tlc/` is the source snapshot.
4. Ask product decisions before presenting the plan. Record the approval in the user's words. Never fabricate approval.
5. Build slice by slice and commit each slice before the next. Do not invent criteria that the plan does not state.
6. Keep the plan break and the final review as sequential internal lenses of codenavi-agent. Label the result `self-verified`. Never create another agent identity.
7. A local commit needs existing session authorization. Push, deploy and production data changes need explicit authorization for that action.
8. Report the plan, commits, review findings and any gate that failed. A failing gate blocks completion.

## Phase resources

- Read [plan.md](references/tlc/references/plan.md) before presenting a plan.
- Read [build.md](references/tlc/references/build.md) before implementation.
- Read [review.md](references/tlc/references/review.md) before the review.
- Read [memory.md](references/tlc/references/memory.md) when pausing or resuming.

Run `python 00_skills/(development)/tlc-spec-lean/scripts/<name>.py` with the arguments required by the phase. On Windows use `python` or `py -3`.

## Examples and failure handling

Example: "plan feature: add a billing guard" writes the plan, builds the approved slices and reports the review. A standalone architecture document routes elsewhere.

Missing Python, Git, evidence or authorization blocks the affected action; report it. Credentials stay in approved runtime providers; never persist secrets. Never fabricate approval.

Source/license/version: [provenance](references/provenance.md). Current TLC source wins where an older assimilated note disagrees with it.
