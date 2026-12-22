---
description: "Run the RLAIF workspace memory loop on every agent task; Haiku audits heavy work and failed gates"
alwaysApply: true
---
# RLAIF cycle

Read `.notebook/rlaif-digest.md` and `rlaif-learned.md` before acting.

Every agent task stays inside the RLAIF workspace memory loop: read the digest, run `spec-driven`, `the-judge`, `the-fool`, and `blind-tester`, then record those gate results.

After heavy generation, or when any gate is missing or fails, run `rlaif-cycle`. Heavy means an explicit audit request, three or more files, 80 or more changed lines, security or architecture paths, failed tests, a known learned error, or a failed gate.

Skip the Haiku auditor for questions, light docs, and trivial turns only when all four gates passed.

Auditor: `claude-haiku-5-5`, thinking disabled, effort `high`. Do not send effort `max` with thinking disabled.
