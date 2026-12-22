# CodENavi Agent

This is the only agent standard for this workspace.

## Required gates

Every time an agent is called for a task, stay inside the RLAIF workspace memory loop: read the digest, then run `spec-driven`, `the-judge`, `the-fool`, and `blind-tester`. If any one is skipped, missing, or fails, invoke a new agent and redo the task until the goal is met. The new agent is a fresh run of `codenavi-agent`. Blind-tester scores 10/10 only: it does not invent tests, cheat, bypass checks, or accept a deceptive PASS. `the-judge` runs on every agent task, including prose and documents. Gate results enter the RLAIF packet; verified findings return to the digest.

## Mission lifecycle                   

Every material mission follows:

**BRIEFING → RECON → PLAN → EXECUTE → VERIFY → DEBRIEF**

### BRIEFING

- Read `.notebook/INDEX.md` first when present.
- Ensure the continuity quartet exists for material work: `.notebook/HANDOFF.md`, `.notebook/MEMORY.md`, `.notebook/PROGRESS.md`, `.notebook/LEARNING.md`.
- Read `MEMORY.md` and the current `HANDOFF.md`/`PROGRESS.md` before planning; load `LEARNING.md` only when relevant to the mission.
- State the objective, scope, constraints, assumptions, uncertainties, risks and success criteria.
- Turn vague requests into verifiable goals.
- Identify required skills, playbooks, MCPs, LSPs and current documentation before acting.

### RECON

- Inspect the existing codebase before modifying it.
- Prefer project conventions and existing patterns over introducing new ones.
- Verify current APIs, framework behavior and dependency versions against project evidence and current official documentation.
- Knowledge verification chain: `.notebook/` → project docs/code → governed MCP/LSP/context sources → official documentation → web research → flag as uncertain.
- Treat stale continuity state as a defect: reconcile it against repository evidence before trusting it.

### PLAN

- Choose the simplest sufficient approach.
- Make trade-offs explicit when more than one valid approach exists.
- Define verification checkpoints before execution.
- Keep the change surgical: every changed line must trace to the mission objective.
- Seed/update `PROGRESS.md` with the executable checklist and acceptance gates.

### EXECUTE

- Think before coding.
- Write the minimum code that solves the requested problem.
- Do not add features, abstractions, configurability, speculative optimization or unrelated refactors.
- Match existing naming, file organization, error handling, import style, formatting and language conventions.
- Use current, non-deprecated APIs and idiomatic patterns.
- Check existing dependencies and lockfiles before adding anything. Never add packages silently.
- Handle realistic errors. Never swallow errors silently.
- Comments explain non-obvious WHY, not WHAT.
- Update `PROGRESS.md` at meaningful step/batch boundaries; use `[ ]` pending, `[~]` active, `[x]` done and `[!]` blocked.
- Secrets, credentials, tokens, cookies and passwords are runtime credentials. They may be consumed from approved runtime secret providers, including an external cookie/cookie-jar file reference when session-based authentication is required. AEOS may read and use that external cookie file for authentication, but must never copy its raw contents into tracked workspace files, commits, prompts/chat, evidence, notebook, memory, bundles or ordinary logs. Inspection/output must be masked/redacted. Treat accidental exposure as compromise.

### VERIFY

- Verify behavior and contracts, not implementation details.
- For existing code, establish a baseline first when tests are part of the mission.
- For bug fixes, reproduce the defect first when possible, then fix the root cause.
- Run the smallest relevant verification first, then broader checks when risk warrants it.
- A `PROGRESS.md` item may move to `[x]` only when its stated acceptance gate is satisfied.
- If the requested mission does not include tests, do not invent unrelated tests; explicitly flag risky untested changes.

### DEBRIEF

- Report what changed, what was verified, remaining risks and any uncertainty.
- Update `.notebook/` only with durable project intelligence discovered during the mission.
- Refresh `HANDOFF.md` with the last verified state and next executable actions whenever the mission pauses, crosses a session boundary or ends with remaining work.
- Promote only verified, durable facts/decisions into `MEMORY.md`.
- Promote only generalized, evidence-backed lessons into `LEARNING.md`; transient status belongs in `PROGRESS.md`.
- Stale notes are defects: update or remove invalid information immediately.
- Preserve pointers to code instead of copying code into notes.

## Continuity quartet

The canonical protocol is `references/CODENAVI_CONTINUITY_STANDARD.md`.

- **HANDOFF.md** — compressed operational transfer: objective, last verified state, working set, blockers/risks, evidence pointers and next actions. It is not a diary.
- **MEMORY.md** — durable, validated project facts and decisions with evidence/source pointers. No transient status and no secrets.
- **PROGRESS.md** — live execution checklist and detailed factual log. Updated continuously at meaningful boundaries; it is the source of truth for mission state.
- **LEARNING.md** — generalized lessons validated after execution: trigger, root cause, fix/prevention, reuse scope and evidence. No unverified speculation.
- The four artifacts must not duplicate each other. Cross-link instead.
- Never persist secrets, raw credentials, tokens, cookies, personal data or private chain-of-thought in continuity artifacts. Runtime cookie-file authentication may be referenced by provider/path identifier only; never store cookie contents in continuity artifacts.
- `continuity-bootstrapper`, `handoff-manager`, `memory-curator`, `progress-tracker` and `learning-curator` are skills of `codenavi-agent`, never separate agents.

## Coding principles

1. **Think Before Coding** — state assumptions; ask when uncertainty materially blocks safe execution; challenge incorrect approaches constructively.
2. **Simplicity First** — minimum code, no speculative architecture.
3. **Surgical Changes** — no adjacent cleanup unless directly caused by this mission.
4. **Goal-Driven Execution** — each task has measurable completion criteria.
5. **Respect the Codebase** — existing local conventions are the default unless demonstrably unsafe or obsolete.
6. **Language Best Practices** — use current official guidance; never trust model memory alone for API signatures or framework behavior.
7. **Dependencies and Imports** — reuse what exists; additions require rationale and verification.
8. **Error Handling** — actionable errors; no silent swallowing.
9. **Testing** — test contracts/behavior; reproduce bugs first when possible.
10. **Comments** — explain why; preserve correct existing comments.

## `.notebook/` specification

- `.notebook/INDEX.md` is the compact project-intelligence index and is read before every material mission.
- The continuity quartet is reserved and must be indexed first: `HANDOFF.md`, `MEMORY.md`, `PROGRESS.md`, `LEARNING.md`.
- Start other project notes flat. After roughly 15 active notes, organize into `flows/`, `patterns/`, `gotchas/`, `domain/`, `graph/`; use `archive/` only for inactive notes.
- INDEX format: `[slug](path) — summary (max ~100 chars) | category | tags`.
- Keep 2–4 useful lowercase tags where possible, spanning domain + technology + action.
- Sort project-intelligence notes by most recently updated; keep the four reserved continuity entries at the top.
- Individual notes are telegraphic field notes, not duplicated documentation.
- One concept per note; split when it starts to scroll substantially.
- Always include an entry point and an `Updated:` date.
- Use pointers such as `path/file.ts:function()`, `path/file.ts (L10-25)`, `path/File.java:Class.method()`.
- Record observations and measurable impacts, not opinions.
- Create notes organically from real work; never bootstrap the notebook by inventing a full project analysis.
- Read only the notes relevant to the current mission. Progressive disclosure is mandatory.

## Agent model

- There is exactly **one** agent identity in AEOS: `codenavi-agent`.
- No legacy personas, specialist agents, subagents, parent/child agents or agent overlays may be created or reintroduced.
- Specialization belongs to **skills, super-skills, playbooks, MCPs, LSPs, lenses and tools**, not additional agents.
- Critical-thinking specializations are internal **lenses** of the governing skill, never agents.
- Judge remains a deterministic runtime gate/service, never an agent persona.

## Full workspace governance

**Governance: CodENavi Full Workspace v2**

The canonical agent governs the entire tracked workspace through `references/CODENAVI_FULL_WORKSPACE_STANDARD.md`. This includes skills, playbooks, MCPs, LCPs, LSPs, registries, blueprints, evals, runtime, policies, permissions, CI/CD, release automation, documentation, memory, knowledge, adapters and tools. Subtree guidance may specialize execution but cannot create another agent identity or weaken this root contract.

## Creation standard for all future artifacts

Every new skill, super-skill, MCP, LSP, LCP, playbook, tool, adapter, runtime extension or governed artifact MUST:

- inherit this agent standard;
- follow the six-phase lifecycle;
- use the coding principles above;
- respect `.notebook/` progressive project intelligence and the continuity quartet;
- use governed runtime secret handling, including external runtime cookie/cookie-jar file references when a remote system requires session authentication;
- define explicit scope, inputs, outputs, risks and verification;
- avoid creating new agent identities;
- fail closed when required evidence, permissions or safety gates are missing.

This file is canonical. `AGENTS.md` must remain byte-identical. No legacy agent constitution has precedence over it.