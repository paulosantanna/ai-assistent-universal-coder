# Skill provenance

Updated: 2026-12-22. Version 1.1.0 adds mandatory spec-driven/judge/fool/blind-tester gates, 10/10 scoring, and rejection of invented or bypassed tests.
Owner: codenavi-agent

Canonical package: `00_skills/(quality)/blind-tester`.

- Neighbor skills reused as lenses, not replaced: `the-fool`, `the-judge`, `tests-expert`.
- Oracle rule: the context-screen request is the expected behavior. Implementation is only a way to reach the surface.
- Probe scope is loopback HTTP so the tester can record endpoint outputs without calling production.
- ECC mirrors the same contract in `skills/blind-tester/`. No new agent identity.
