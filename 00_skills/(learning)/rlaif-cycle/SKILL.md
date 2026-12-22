---
name: rlaif-cycle
description: "Run the RLAIF workspace memory loop around the four agent gates. Use for ciclo RLAIF or a failed gate. Do NOT use to skip spec-driven, the-judge, the-fool, or blind-tester."
license: CC-BY-4.0
metadata:
  author: AEOS
  version: 1.1.0
  owner_agent: codenavi-agent
---

# rlaif-cycle

Governance: CodENavi Full Workspace v2 (BRIEFING→DEBRIEF); skill of `codenavi-agent`; inherits `AGENTS.md`. Lenses are internal; no new agent identities; no bypass of secret or permission gates.

## Mission

Keep the generator on written rules. `spec-driven`, `the-judge`, `the-fool`, and `blind-tester` run inside this loop. After heavy work or a failed gate, Haiku 5.5 audits a bounded packet. Verified findings become digest rules the next run reads first.

## Workflow

1. Read `.notebook/rlaif-digest.md` and `.cursor/rules/rlaif-learned.md` before acting.
2. Run `spec-driven`, `the-judge`, `the-fool`, and `blind-tester`.
3. After generation, run `py -3 "00_skills/(learning)/rlaif-cycle/scripts/rlaif_cycle.py" plan --request "..." --files a,b --lines N --spec-driven pass --judge pass --fool pass --blind-tester 10`.
4. If `action` is `skip`, stop the auditor. The four gates still had to run.
5. If `action` is `audit`, follow [procedure](references/procedure.md). The packet includes the gate results.
6. Apply correction instructions in this window. Re-audit once. Stop at two rounds.
7. Run `learn` only on evidence-backed findings. Promote durable lessons with learning-curator after verification.

## Auditor contract

Model `claude-haiku-5-5`, thinking disabled, effort `high`. Effort `max` with thinking disabled is illegal. Transport is the Messages API and `ANTHROPIC_API_KEY`. Claude Code login cannot disable Haiku 5.5 thinking. Missing key blocks the audit. The generator does not audit itself.

## Inputs and outputs

Inputs: request, changed files, line count, four gate results, optional diff, digest.
Outputs: `skip`, or JSON `pass|fix|block`, plus promoted digest rules.

## Verification

From the package scripts folder: `py -3 test_rlaif_cycle.py`.

## Stop

Skip the auditor for questions, light docs, and round 3, unless a gate failed or is missing. Block on secrets in the packet, a missing key, or thinking blocks in the response.

Provenance: [provenance](references/provenance.md).

## Response

Output: result first, then evidence (paths, commands, results), blockers and next step. No narration or restated instructions. Follow a defined output schema exactly. Reply in the user's language.
