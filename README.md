# AI Assistent Universal Coder

Governed engineering workspace: skills, MCP servers, playbooks and quality gates used by one agent identity, `codenavi-agent`.

## Start here

| Need | File |
|---|---|
| Operating rules | [AGENTS.md](AGENTS.md) |
| How to work in the repository | [docs/WORKSPACE_GUIDE.md](docs/WORKSPACE_GUIDE.md) |
| What is enforced, and what is not | [docs/GOVERNANCE_COVERAGE.md](docs/GOVERNANCE_COVERAGE.md) |
| Skill catalog | [00_skills/INDEX.md](00_skills/INDEX.md) |
| MCP and LSP registration | [quality/capabilities.json](quality/capabilities.json) |

## Verify before publishing

```bash
python -m pip install --require-hashes -r quality/requirements.txt
python quality/validate.py --runtime
python quality/prepush/prepush.py --repo .
```

The first gate checks skill and server contracts. The second checks vulnerabilities, outdated libraries and runtimes, executables, SAST and secrets, using live sources. A failing gate blocks publication.

Per-project test commands are in section 11 of the workspace guide.
