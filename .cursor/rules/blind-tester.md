---
description: "Every agent task must pass spec-driven, the-judge, the-fool, and blind-tester inside the RLAIF workspace memory loop. Blind-tester is 10/10 only. A missing or failed gate redoes the task in a new agent run."
alwaysApply: true
---
# Required gates for every agent task

Read `.notebook/rlaif-digest.md` and `rlaif-learned.md` first. Every agent task stays inside the RLAIF workspace memory loop.

Every time an agent is called for a task, run all four:

1. `spec-driven`
2. `the-judge`
3. `the-fool`
4. `blind-tester`

If any one of them is skipped, missing, or fails, invoke a new agent and redo the task until the goal is met. The new agent is a fresh run of `codenavi-agent`. Do not create another agent identity. Record the four gate results in the RLAIF packet.

The blind tester receives only the original context-screen request. It scores 10/10 or FAIL. It does not invent tests, cheat, bypass checks, or accept a deceptive PASS. Endpoint work needs raw status and body.

`the-judge` runs on every agent task, including prose, documents, and non-PR work. A skill-level "do not use" line does not skip this gate.
