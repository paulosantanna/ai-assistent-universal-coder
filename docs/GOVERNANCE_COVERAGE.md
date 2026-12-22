# CodENavi Full Workspace Governance Coverage

Governance: CodENavi Full Workspace v2

Updated: 2026-12-22. Entry points: [AGENTS.md](../AGENTS.md), [full workspace standard](../references/CODENAVI_FULL_WORKSPACE_STANDARD.md), [quality gate](../quality/README.md).

## Coverage rule

Every tracked file is governed by the root `AGENTS.md`. There is one agent identity, `codenavi-agent`; a local contract specializes the root standard and cannot weaken it. The lifecycle is **BRIEFING → RECON → PLAN → EXECUTE → VERIFY → DEBRIEF**.

The former `aeos/` runtime tree and its `npm run aeos:*` guards were removed. Do not treat them as enforcement.

## What is enforced mechanically

| Surface | Source of truth | Check |
|---|---|---|
| Skills | `00_skills/`, `00_skills/catalog.json`, `00_skills/skills.registry.yaml` | `python quality/validate.py --runtime` (contract, hashes, reviews, routing) |
| Discovery entries | `.agents/skills/` | the same gate; `skills/` holds compatibility pointers |
| MCP and LSP servers | `quality/capabilities.json` | the same gate (protocol and tool-list probe only) |
| Provider adapters | `kinghost-control-mcp/AGENT.md`, `kinghost-commerce-mcp/AGENT.md` | registered as adapter or quarantined, not MCP-conformant |
| Playbooks | `playbooks/`, contracts beside each family | only `playbooks/fixall` has an automated validator |
| Documentation | `docs/AGENT.md` | manual review |

## Limits

The gate proves structure, integrity and declared contracts. It does not prove routing accuracy, functional quality of a skill, or security of a remote action.
