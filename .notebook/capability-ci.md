# Capability CI

Updated: 2026-12-31
Entry point: quality/README.md; .github/workflows/aeos-enterprise-ci.template.yml

- Gate source: quality/validate.py + existing skill-factory/skill-architect. Baseline and reviews are package hashes, not enterprise effectiveness scores.
- Source authority: quality/tlc-upstream.json; official current control hashes checked on every maintenance run. Unknown rule change/network error blocks publication.
- Control drift runbook: `CONTRIBUTING.md` re-pins itself (`ADVISORY` in quality/upstream.py:verify_controls). On `Unsupported TLC rule change: <path>` (validators/checklist), diff that file from the locked commit to upstream main, adapt the local gate if it consumes the change, then update the hash in quality/tlc-upstream.json.
- Self-healing limits: failing skill contract is held and retried; auto-import with a locally rewritten review is preserved; quality/notify.py keeps one issue. Repository code errors are not auto-fixed.
- Automatic update explicitly chosen by user: new TLC packages and untouched auto-imports; preserve curated adaptations. Read-only candidate job, bounded artifact, separate publisher, normal master push; no runtime installation.
- MCP inventory: quality/capabilities.json. KingHost control is a custom envelope adapter with real offline self-test; other three legacy packages quarantined. No local LSP installed. Active additions require contract/protocol handshake; quarantine is not protocol PASS.
- Portability: textual SHA uses UTF-8/LF, binary SHA exact; acquired_sha256 retains historical CRLF acquisition hashes. Gate passes Windows and exact Git export before remote claim.
- Evidence: .aeos/quality/ reports locally and GitHub workflow artifacts; tests in quality/tests/test_gates.py. Local baseline441 export hash errors demonstrated why old Windows-only acceptance was insufficient.
