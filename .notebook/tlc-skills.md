# TLC skill catalog

Updated: 2026-12-12
Entry point: `00_skills/INDEX.md`.

- Catalog lock: `tech-leads-club/agent-skills` `790fa0e270b08398d381de1d759c1883d7daf810` (2026-12-12). 350 canonical packages, 3 aliases, 97 TLC registry skills. New: `skill-validator` 2.1.0, `tlc-tickets` 1.1.1, `tlc-trace` 1.3.0. Refreshed: domain-analysis cohesion score, tlc-discover 0.10.0, tlc-plan 1.1.1, tlc-implement 1.2.0, tlc-spec-driven 5.1.0, tlc-spec-lean 3.4.0. `quality/validate.py` requires every snapshot skill to be installed. Evidence: `quality/tlc-snapshot.json`.

- Canonical root: `00_skills/(category)/skill-name/`; user confirmed this root and preservation of external deletions.
- 324 active catalog packages (2026-11-09; 302 on 2026-10-26; `studio-creation-tlc` added 2026-11-09), plus 3 aliases; the source breakdown is in `catalog.json` (`source`). Impeccable 4.1.1 is hash-pinned and kept verbatim. Three original upstream IDs are aliases where folders differ.
- TLC pinned at `6df68d52028b9261058231e0f4998048c0352f45`; 777 source resources retained byte-for-byte under package-local `references/tlc/` with licenses/hashes.
- Photos: 770 source IDs, 389 unique images, IMG_2112–IMG_2500. Safe accounting in `00_skills/images.manifest.json`; ordered requirements in `00_skills/STANDARD.md`.
- Entry cap applies to all physical lines including frontmatter; long instructions are section modules with load conditions.
- Native discovery: 305 `.agents/skills/` entries (302+three aliases); existing `.codex/skills/deploy-expert-unique` points to canonical instructions. Legacy `skills/` is compatibility.
- Validator: `00_skills/(creation)/skill-factory/scripts/validate-workspace.py`; actual report and verification scope: `00_skills/validation.report.json`, `00_skills/VERIFICATION.md`.
- Original resources: all 1,467 files of 215 migrated packages accounted; 195 non-Markdown files byte-preserved and two with path-only adaptations. Summary: `00_skills/migration.manifest.json:resource_preservation`.
- Catalog/registry are instruction discovery. Deleted AEOS runtime bindings are historical; do not infer a connected MCP/provider from a package or resurrect deleted runtime files.
- New source batch: 77 images IMG_2700–IMG_2776, OCR/visual accounting in `00_skills/images.2026-10-13.manifest.json`; update/structure/gaps in `PHOTO-UPDATE.md`/`PHOTO-STRUCTURE.md`. Impeccable 4.1.1 is pinned to `5a149f3fdb1b5793f10567233b1dcab98fc305fd`, Apache-2.0; imported scripts/references and four sequential lenses have hashes in its source manifest.
- Structural report (2026-11-09): PASS, zero errors, 76 pre-existing architect warnings; 897 SKILL.md entrypoints <=100 physical lines (maximum 99), 2,980 resolved operative links. Evidence: `00_skills/validation.report.json`. Fixture checks (30 CLI/FFmpeg/Chromium, 107 JavaScript syntax) stay in `00_skills/photo-update-verification.json`. No speech-engine accuracy, real speaker-quality, corporate access or independent blind cognition is claimed.
- Numbered folders are source-derived organizational placeholders. Name-only skill folders have no SKILL.md/discovery entry until their real contracts exist. `dark-videos-knowledge-base` remains outside catalog; its historical map body is preserved verbatim in a module.
