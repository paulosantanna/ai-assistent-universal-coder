# TLC spec versions

Updated: 2026-12-12
Entry point: `00_skills/upstream.manifest.json` entries tlc-spec-driven and tlc-spec-lean.

- Driven 5.1.0 and lean 3.4.0: TLC catalog commit `790fa0e270b08398d381de1d759c1883d7daf810`. Applies to spec-driven, tlc-spec-driven, spec-driven-lean and tlc-spec-lean.
- Source snapshots live under `references/tlc/`. Executable copies under `scripts/` match that commit, including its Windows handling. Sub-agent roles stay sequential lenses of codenavi-agent.
- Earlier pins 4.0.0 `ef2672d` and 2.0.0 `2fca1d1` are superseded by the 2026-12-12 catalog refresh.
- Native discovery, catalog, registry, policies and provenance synchronized. Existing Node invocations forward to the same Python gates.
- Local selftests: 20 killed mutants per driven package and 72 per lean package, no survivors. Structure and integrity gates pass; isolated proof success/failure/recovery and Windows timeout verified.
- Bun-specific integration unexecuted because Bun is absent; general proof execution verified separately. No independent review claimed: source verifier roles are sequential local lenses under root governance.
- Publishing request explicitly authorizes PR/merge into repository default branch master, followed by checks on the final merge SHA. No main branch exists.
- Compensation: revert the scoped PR commit through normal review; no force push or branch-protection bypass.
