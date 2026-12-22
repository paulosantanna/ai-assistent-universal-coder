---
name: parallel-scheduler
description: "Create deterministic safe schedules for playbook tasks from dependency sets. Use for parallel scheduling. Do NOT use for unapproved remote writes."
license: CC-BY-4.0
metadata:
  author: AEOS
  version: 1.0.0
  owner_agent: codenavi-agent
---

RLAIF workspace memory loop: read the digest first.

# Skill: parallel-scheduler

Governance: CodENavi Full Workspace v2 (BRIEFING→DEBRIEF); skill of `codenavi-agent`; inherits `AGENTS.md`. Lenses are internal; no new agent identities; no bypass of secret or permission gates.

## Mission

Create deterministic safe schedules for playbook tasks using dependency graph and read/write sets.

## Allowed Actions

- Read AEOS configs through Tool Router.
- Read registries through Tool Router.
- Read evidence and reports.
- Generate reports under `.aeos/reports`.
- Generate evidence under `.aeos/evidence`.

## Forbidden Actions

- Direct filesystem access.
- Direct MCP invocation.
- Secret exposure.
- Approval bypass.
- Policy bypass.
- Unapproved mutation.
- Unsupported factual claims.

## Required Evidence

- config refs
- registry refs
- tool call refs
- policy decision refs
- permission decision refs
- generated report refs

## Prompt Contract

- State the objective, target scope, assumptions and constraints before execution.
- Use only evidence-backed facts; mark uncertainty explicitly.
- Route tool access through approved command, MCP or Tool Router paths.
- Redact secrets, credentials, tokens and sensitive values.
- Return facts, assumptions, risks, recommendations, evidence_refs and blocking_conditions when applicable.
- Stop when required evidence, permissions, policy approval or input context is missing.

## Quality Gates

- Facts cite evidence.
- Assumptions are marked.
- Risks are classified.
- Blocking conditions are explicit.
- No raw secrets.
- Judge can validate outputs deterministically.

Provenance: [provenance](references/provenance.md). Examples and failures: [usage and verification](references/usage-and-verification.md), read when selecting the skill or a step fails.

## Response

Output: result first, then evidence (paths, commands, results), blockers and next step. No narration or restated instructions. Follow a defined output schema exactly. Reply in the user's language.
