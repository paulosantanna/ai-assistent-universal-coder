# RLAIF workspace memory loop — 2026-12-22

Updated: 2026-12-22. Entry point: `00_skills/(learning)/rlaif-cycle/SKILL.md`.

- [x] BRIEFING: todos no loop RLAIF; digest primeiro; gates no packet.
- [x] RECON: helpers, digests, skills e agents vivos dos dois workspaces.
- [x] PLAN: testes primeiro; gate ausente/falho força audit.
- [x] EXECUTE: helpers, regras, skills, agents e cópias de host.
- [x] VERIFY: ECC 12/12; Universal 12/12; `validate-workspace.py` PASS; tester cego PASS 10/10.
- [x] DEBRIEF: sem commit. Haiku live bloqueado sem `ANTHROPIC_API_KEY`.

# Gates obrigatórios e blind-tester 10/10 — 2026-12-22

Updated: 2026-12-22. Entry point: `00_skills/(quality)/blind-tester/SKILL.md`.

- [x] BRIEFING: quatro gates em toda tarefa; redo com novo agent; blind-tester 10/10.
- [x] RECON: regras, skills, helpers e superfícies always-on dos dois workspaces.
- [x] PLAN: plan/gates/packet/freeze/verdict endurecidos; testes primeiro.
- [x] EXECUTE: regras, skills, agentes ECC, SessionStart, descoberta Codex.
- [x] VERIFY: ECC 6/6; tester cego PASS 10/10 depois de três FAIL e redo.
- [x] DEBRIEF: sem commit.

# Blind tester — um implementa, o outro testa às cegas — 2026-12-22

Updated: 2026-12-22. Entry point: `00_skills/(quality)/blind-tester/SKILL.md`.

- [x] BRIEFING: dois papéis, the-fool + the-judge em tarefa material, skill de teste cego de código e endpoints.
- [x] RECON: the-judge, the-fool, tests-expert, rlaif-cycle, catálogo e regras always-apply.
- [x] PLAN: packet cego, charter congelado, probe loopback, verdict com evidência crua.
- [x] EXECUTE: skill nos dois workspaces; agente ECC; regras always-apply.
- [x] VERIFY: ECC 6/6; AEOS helper passou; validate_skill PASS; validate-workspace PASS (401); tester cego independente PASS.
- [x] DEBRIEF: AGENTS.md do Universal permanece byte-identical. Sem commit.

# Ciclo RLAIF — Grok gera, Haiku audita, memória grava — 2026-12-21

Updated: 2026-12-21. Entry point: `00_skills/(learning)/rlaif-cycle/SKILL.md`.

- [x] BRIEFING: ciclo Gerador → Auditor Haiku 5.5 → regras escritas, só em tarefa pesada.
- [x] RECON: continuous-learning-v2, the-judge, learning-curator, Haiku 5.5 docs, Claude Code 2.1.353.
- [x] PLAN: gate determinístico, pacote limitado, Messages API com thinking disabled e effort high.
- [x] EXECUTE: skill `rlaif-cycle` no Universal e no ECC; regras always-apply; digest vazio.
- [x] VERIFY: Node 9/9; Python 9/9; `validate_skill.py` PASS; `validate-workspace.py` PASS (400 skills); plan skip/audit conferido; audit sem chave sai 2.
- [x] DEBRIEF: auditoria ao vivo bloqueada sem `ANTHROPIC_API_KEY`. `quality/validate.py` ainda falha no conflito pré-existente de `quality/tlc-upstream.json`.

# DeepSeek V4.1 - mapa do runtime - 2026-12-18

Updated: 2026-12-18. Entry point: `07_mapeamentos/deepseek-v41-2026-12-18/README.md`.

- [x] Inventario dos clones em `D:/Git` no main e dos pinos de `sglang/python/pyproject.toml`.
- [x] Matriz das 405 skills Universal e 437 ECC em `skills.csv`.
- [x] Copia da evidencia no ECC `.notebook/deepseek-v41/`.
- [x] Download parcial de shards interrompido e apagado.


## 2026-12-22 — skill re-evaluation pass over `00_skills/` (canonical per `skills.registry.yaml`)
- [x] Scored 404 skills with the TLC scorer; baseline blocked 8, median ~92.
- [x] Unblocked six skills: real `curl | sh` recommendations replaced, allowlists for doc examples, nestjs test password moved to env vars.
- [x] Fixed `perfect-skill` example (blocked, missing negative scope and sections).
- [x] Added a "Bundled references" index to 198 skills with unreferenced files; six vendor doc trees (>30 files) left as-is.
- [x] Repointed 17 broken references (figma, web-design-guidelines, modular-decomposition, continuity-bootstrapper, java-version-expert, si-* cross-skill paths).
- [x] Expanded 8 terse descriptions with trigger and negative-scope clauses.
- [x] Final: blocked 1 (intentional anti-pattern fixture), broken references 0, selftest of skill-validator passes (31 killed).
- [ ] Open: TROUBLESHOOTING missing in ~398 skills, EXAMPLES missing in ~381 (content work, per skill).
- [ ] Open: `.agents/skills/` (405) and `skills/` (263) are diverging copies, not synced with `00_skills/`; not changed.

## 2026-12-22 — sync, gate repair and MCP/playbook/doc pass (corrects the entry above)
- [x] The "Bundled references" index broke the 100-line skill contract; removed from all 198 skills.
- [x] Three `.trustscore-allowlist` files and three edits to hash-protected upstream snapshots were reverted.
- [x] Catalog, registry missions, mirror descriptions and hash reviews updated; simulated gate 430 -> 10 errors.
- [x] Tests: quality 43, fixall 8, qa-expert 5, pentexpert 5, cloud-architecture 39, rag-graph-laya 22 (.venv), kinghost self-test.
- [x] `docs/GOVERNANCE_COVERAGE.md` and `docs/WORKSPACE_GUIDE.md` no longer describe the removed `aeos/` tree.
- [x] 2026-12-22: the four rebase conflicts were resolved and marked; `rebase --continue` was not run.
- [!] Remaining gate errors: blind-tester, rlaif-cycle, si-curriculum-index, spec-driven, tlc-spec-driven reviews; spec-driven, the-fool, the-judge catalog digests/reviews (pre-existing edits).

## 2026-12-22 — workspace health pass (no rebase, nothing reverted)
- [x] Gate PASS; all tracked .py/.mjs/.cjs/.json parse; project tests run and passing.
- [x] Voice-profile validator no longer fails open without `jsonschema`; two invalid documentary scene JSON files fixed.
- [ ] Not covered: content accuracy of notes/docs folders, quarantined MCP behaviour, TROUBLESHOOTING/EXAMPLES sections (~390 skills).

## 2026-12-22 — production readiness pass (prepush gate)
- [x] Dependencies updated; prepush findings 76 -> 8. RPG build, scraper parsing and RAG tests re-run.
- [x] capability gate: owner approved re-pinning the two quarantined MCP baselines (2026-12-22); both stay quarantined.
- [!] domutils 3.2.2 CVEs: cheerio chain has no compatible fix. graphiti-core 1.0 needs a live Neo4j port. Node 26.15.1 is a machine upgrade. SAST catalog needs rule review.
- [ ] Owner decisions: LICENSE, security contact.

## 2026-12-22 — both gates green, rebase finished
- [x] prepush PASS and capability gate PASS. domutils removed (scraper uses parse5), graphiti-core 1.0.1 adapter ported, Node 26.15.1.
- [x] continuous-training-mcp baseline re-pinned after the parser change; still quarantined.
- [!] Graphiti 1.0 adapter is covered by signature-bound mocks only; run it against a live Neo4j before relying on graph writes.
- [!] rag stdio test assumes port 8765 is free; set RGL_SERVICE_URL when an editor holds it.

## 2026-12-31 — TLC maintenance self-healing
- [x] Root cause fixed; quality tests 53/53; `validate.py --runtime` PASS (Python 3.13 locally, CI uses 3.15.3); publish rehearsal on a throwaway remote.
- [ ] Merge the PR, then run `TLC daily capability maintenance` once by workflow_dispatch.
- [x] pre-existing prepush findings fixed: pyarrow 27.0.0 (GHSA-9v8h-qqgm-4m35), mcp/fastapi/laya/trl/vite/tsx; SAST aligned to 58d30412 (upstream diff: one Renovate rule); rag 24 tests PASS on 3.15.3.
- [!] training extras (laya 0.7.1, trl 1.21.0, pyarrow) not exercised: no training run.
- [!] requirements-*.lock are uv exports: regenerate them on uv Dependabot PRs; a ts-scraper bump also needs the quarantine baseline re-pinned.
