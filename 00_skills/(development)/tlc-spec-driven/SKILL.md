---
name: tlc-spec-driven
description: "Tech Lead Club spec-driven 5.1.0: Specify, Design, Tasks, Execute with EARS criteria, vertical slices and a commit each. Use for \"tlc-spec-driven\", \"specify feature\", \"implement\", \"verify work\". Do NOT use for pure architecture decomposition or standalone technical design documents."
license: CC-BY-4.0
metadata:
  author: "Felipe Rodrigues - github.com/felipfr"
  version: 5.1.0
  owner_agent: codenavi-agent
---

# tlc-spec-driven

Governance: CodENavi Full Workspace v2 (BRIEFING→DEBRIEF); skill of `codenavi-agent`; inherits `AGENTS.md`. Lenses are internal; no new agent identities; no bypass of secret or permission gates.

This gate runs inside the RLAIF workspace memory loop. Read `.notebook/rlaif-digest.md` first.

## Mission

Specify, then Design and Tasks only when the size needs them, then Execute. Ask every product decision before approval, write EARS criteria, and ship one vertical slice with one commit at a time.

## Workflow

1. Inspect the request, target and continuity quartet; define observable success and size the feature.
2. Read the [official 5.1.0 contract](references/tlc/UPSTREAM.md) before acting. Read each phase reference completely when that phase applies.
3. Use local `scripts/` for the gates. `references/tlc/` is the source snapshot. `.specs/` belongs to the target project. Pass `--root` when the working directory differs.
4. Record real approvals and quoted answers in the feature files. Never fabricate approval.
5. Derive tests from requirement IDs. Run validate_spec.py, validate_tasks.py, check_commit.py, check_proofs.py and validate_verification.py. Run selftest.py after a validator change. Never weaken a check to obtain a pass.
6. Keep author, verifier and screen review as sequential internal lenses of codenavi-agent. Label the result `self-verified`. Never claim independent review and never create another agent identity.
7. A local commit needs existing session authorization. Push, deploy and production data changes need explicit authorization for that action.
8. Report artifacts, gates, proof HEAD and open findings. A failing gate blocks completion.

## Phase resources

- Read [specify.md](references/tlc/references/specify.md) before specifying.
- Read [discuss.md](references/tlc/references/discuss.md) when a product decision is open.
- Read [design.md](references/tlc/references/design.md) when architecture is needed.
- Read [review.md](references/tlc/references/review.md) before a cold read of the plan.
- Read [tasks.md](references/tlc/references/tasks.md) before defining slices.
- Read [implement.md](references/tlc/references/implement.md) before execution.
- Read [validate.md](references/tlc/references/validate.md) when verifying completion.
- Read [verify-screens.md](references/tlc/references/verify-screens.md) when a criterion cites a capture.
- Read [memory.md](references/tlc/references/memory.md) when pausing or resuming.

Run `python 00_skills/(development)/tlc-spec-driven/scripts/<name>.py` with the arguments required by the phase. On Windows use `python` or `py -3`.

## Examples and failure handling

Example: "specify feature: add a billing guard" inspects the target, writes criteria and builds inside the approved scope. A standalone architecture document routes elsewhere.

Missing Python, Git, evidence or authorization blocks the affected action; report it. Credentials stay in approved runtime providers; never persist secrets. Never fabricate approval.

Source/license/version: [provenance](references/provenance.md). Current TLC source wins where an older assimilated note disagrees with it.
