---
name: blind-tester
description: "Ultra-rigorous 10/10 blind test of every agent task from the original context request. Use for teste cego or any agent task. Do NOT use to invent tests, bypass checks, or trust the first agent."
license: CC-BY-4.0
metadata:
  author: AEOS
  version: 1.1.0
  owner_agent: codenavi-agent
---

# Blind tester

Governance: CodENavi Full Workspace v2 (BRIEFING→DEBRIEF); skill of `codenavi-agent`; inherits `AGENTS.md`. Lenses are internal; no new agent identities; no bypass of secret or permission gates.

Every agent task runs inside the RLAIF workspace memory loop. Read `.notebook/rlaif-digest.md` first. Then run `spec-driven`, `the-judge`, `the-fool`, and this tester. If any gate is missing or fails, a new agent is invoked to redo the task. That new agent is a fresh run of `codenavi-agent`, not a new identity. Record the gate results in the RLAIF packet.

The oracle is the request on the context screen. Nothing passes below 10/10. This tester does not invent tests, cheat, bypass checks, or accept a deceptive PASS.

Read `the-fool` and `the-judge` before scoring.

## Workflow

1. Run `node "00_skills/(quality)/blind-tester/scripts/blind-tester.js" plan --request "..."`. Every non-empty request returns `gates`.
2. Run spec-driven, the-judge, the-fool, and this blind test. Then `gates --spec-driven pass --judge pass --fool pass --blind-tester pass`.
3. If `gates` returns `redo`, invoke a new agent and repeat until the goal is met.
4. Build a packet with `packet`. An implementer summary fails closed.
5. Write one check per requested outcome. Each check needs `oracle_quote` copied from the request. A quote absent from the request is an invented test.
6. Freeze with `freeze`. A later edit of `expect` is `ORACLE_TAMPERED`.
7. Exercise the real surface. HTTP uses loopback `probe`. Charter, Fool/Judge, and spawn contract: [procedure](references/procedure.md).
8. Score with `verdict`. PASS needs raw evidence and 10/10 on every check. 9/10, a skipped check, or a bypass flag is FAIL.

## Blind contract

Inputs: context-screen request, workspace, optional loopback base URL, changed files.
Hidden: implementer transcript, claimed PASS, self-assessment.
Outputs: charter hash, evidence paths, score, `PASS` or `FAIL`.

## Stop

Stop without PASS when a gate is missing, the score is below 10, a check was invented, a test was bypassed, the app is not on loopback, or the packet contains a secret-like token.

## Example

User says: "POST /login rejeita senha vazia."
Result: one HTTP check quoted from that request. Score 9 or a 200 with a session is FAIL. An extra check the user did not ask for is an invented test.

Provenance: [provenance](references/provenance.md).

## Response

Output: result first, then evidence (paths, commands, results), blockers and next step. No narration or restated instructions. Follow a defined output schema exactly. Reply in the user's language.
