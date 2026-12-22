---
name: "fleet-mapping"
description: "Map sigla fleet dependencies. Use for mapear a sigla. Do NOT use to fix bugs, provision infra, mutate production or invent business rules."
license: "CC-BY-4.0"
metadata:
  author: "AEOS; photographic reference supplied by user"
  version: "1.1.0"
  owner_agent: "codenavi-agent"
---

RLAIF workspace memory loop: read the digest first.

# fleet-mapping

Governance: CodENavi Full Workspace v2 (BRIEFING→DEBRIEF); skill of `codenavi-agent`; inherits `AGENTS.md`. Lenses are internal; no new agent identities; no bypass of secret or permission gates.

## Workflow

1. Intake the complete authorized repository list, access, existing maps, output and coverage gates. Read human/domain inputs before interpreting code; unknown sigla meaning remains unknown.
2. Resolve terminology from most specific to broadest: repository → sigla → corporate. Read [knowledge layers](references/knowledge-layers.md) before creating notes or directories.
3. Map one repository at a time with codenavi; use [mapping playbook](references/mapping-playbook.md) and preserve the established [ten dimensions](references/dimensions.md). Record full path/line pointers, exact versions and observed/inferred/unknown distinctions.
4. For external owners, read [cross-sigla](references/cross-sigla.md). Discover candidates in bounded batches, map only consumed repositories, checkpoint depth work, reconcile both ends and keep unresolved/failed clones visible.
5. Record journeys from business trigger through entrypoint, layers, integration, data and result/error. Build bidirectional consumes/consumed-by graph pointers from verified interfaces, not names.
6. Distinguish repository default-branch snapshot from deployed runtime using [runtime evidence](references/runtime-evidence.md). Keep active slots/image tags in timestamped read-only reports; do not bake volatile values into canonical knowledge.
7. Fill the local [sigla templates](templates/sigla) and [notebook templates](templates/notebook) only with evidence. Use [report contract](references/relatorio.md) and report-design for consolidation, with exact complete totals and visible gaps.
8. Validate schema, cited values, coverage, redaction, local/offline report behavior and no unauthorized changes. Merge only inspected fields; never erase richer existing values with null.

## Inputs, outputs and stop

Inputs: authorized fleet, scoped human knowledge and accessible source. Outputs: per-repo maps, layered glossary, graph, offline report and unresolved evidence/access/asset gaps.
Root: 01_siglas/_comum, 01_siglas/SIGLA, 02_repositorios/SIGLA/REPO/.notebook, 04_visao_sistemica. Repositories are read-only mirrors unless the task authorizes edits.
Never spawn another identity. A sequential lens is not independent blind review. No assumptions about corporate org, deployment region or credentials from the sample photos.
Source: IMG_2732–IMG_2738; photographed version 1.1.0.

## Examples and failure handling

Example: “mapear a sigla X” → read supplied perfil/glossário, map authorized repos, reconcile interfaces and produce complete-coverage report; an external dependency maps only the consumed repository. Failure: inaccessible repo/runtime → visible gap, never invented content or production state.

## Retained resources

- Read [retained provenance](references/provenance.md) only for its matching mode; this entry and root governance take precedence.
- Read [retained usage-and-verification](references/usage-and-verification.md) only for its matching mode; this entry and root governance take precedence.

## Response

Output: result first, then evidence (paths, commands, results), blockers and next step. No narration or restated instructions. Follow a defined output schema exactly. Reply in the user's language.
