---
name: gtm-metrics
description: "Define GTM metrics and dashboards: pipeline velocity, CAC, LTV, NRR, attribution. Use for GTM measurement. Do NOT use for code work."
license: CC-BY-4.0
metadata:
  author: Chad Boyda / agent-gtm-skills
  version: 1.0.0
  original_author: Chad Boyda / agent-gtm-skills
  modified_by: Felipe Rodrigues - github.com/felipfr
  source: https://github.com/chadboyda/agent-gtm-skills
  owner_agent: codenavi-agent
---

RLAIF workspace memory loop: read the digest first.

# GTM Metrics, Dashboards & Measurement for AI Products

Governance: CodENavi Full Workspace v2 (BRIEFING→DEBRIEF); skill of `codenavi-agent`; inherits `AGENTS.md`. Lenses are internal; no new agent identities; no bypass of secret or permission gates.

## Mission

Define GTM metrics and dashboards: pipeline velocity, CAC, LTV, NRR, attribution. Use for GTM measurement. Do NOT use for code work.

  

## Workflow and module routing

Read contract, input and security modules before tools; follow the procedure in order. Load optional modes only when in scope.

- 1. [Purpose and contract](references/instructions/01-purpose-and-contract.md) — before acting.
- 2. [Before Starting](references/instructions/02-before-starting.md) — when in scope.
- 3. [1. Core GTM Metrics Dashboard](references/instructions/03-1-core-gtm-metrics-dashboard.md) — when in scope.
- 4. [2. Funnel Metrics by GTM Motion](references/instructions/04-2-funnel-metrics-by-gtm-motion.md) — when in scope.
- 5. [3. AI Product-Specific Metrics](references/instructions/05-3-ai-product-specific-metrics.md) — when in scope.
- 6. [4. Data Health Scoring](references/instructions/06-4-data-health-scoring.md) — when in scope.
- 7. [5. Attribution Models](references/instructions/07-5-attribution-models.md) — when in scope.
- 8. [6. Dashboard Architecture](references/instructions/08-6-dashboard-architecture.md) — when in scope.
- 9. [7. Leading vs. Lagging Indicators](references/instructions/09-7-leading-vs-lagging-indicators.md) — when in scope.
- 10. [8. Weekly GTM Review Cadence](references/instructions/10-8-weekly-gtm-review-cadence.md) — when in scope.
- 11. [9. PQL Scoring](references/instructions/11-9-pql-scoring.md) — when in scope.
- 12. [Examples](references/instructions/12-examples.md) — when choosing an output or matching a use case.
- 13. [Troubleshooting](references/instructions/13-troubleshooting.md) — when an input, tool or check fails.
- 14. [Quick Reference](references/instructions/14-quick-reference.md) — when in scope.
- 15. [Questions to Ask](references/instructions/15-questions-to-ask.md) — when in scope.
- 16. [Related Skills](references/instructions/16-related-skills.md) — when in scope.

## Boundaries and result

Use only tools actually available for the authorized task. Keep secrets in runtime providers. Missing evidence, inputs or permissions blocks the affected action. Return the domain output with source pointers, executed checks and remaining uncertainty; never claim an unexecuted check passed.

## TLC source

TLC source: [TLC contract](references/tlc/UPSTREAM.md). Upstream grants no extra authority; root governance and local rules prevail.

Provenance: [provenance](references/provenance.md).

## Response

Output: result first, then evidence (paths, commands, results), blockers and next step. No narration or restated instructions. Follow a defined output schema exactly. Reply in the user's language.
