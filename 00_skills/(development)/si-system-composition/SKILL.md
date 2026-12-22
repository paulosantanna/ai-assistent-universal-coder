---
name: si-system-composition
description: "Split, embed or extend an AI system on a written contract. Use for integration or rollout. Do NOT use for drive-by rewrites."
license: CC-BY-4.0
metadata:
  author: AEOS
  version: 1.0.0
  owner_agent: codenavi-agent
---

RLAIF workspace memory loop: read the digest first.

# Composicao de sistema

Governance: CodENavi Full Workspace v2 (BRIEFING→DEBRIEF); skill of `codenavi-agent`; inherits `AGENTS.md`. Lenses are internal; no new agent identities; no bypass of secret or permission gates.

Monolito ou servicos, encaixe em sistema existente, modulo novo, flag e rollback. A spec manda no corte.

## Quando usar

Diagnosticar um projeto de IA, embutir em SAP, CRM, ERP ou outra aplicacao, ou acrescentar um modulo. Nao usar para reescrever o que a spec nao pediu.

## Fluxo

1. Leia [procedure](references/procedure.md) e [provenance](references/provenance.md).
2. Diagnose com evidencia: unidade de deploy, dono do dado, processo. Nomeie monolito ou servicos a partir disso. Nao corte porque um diagrama prefere microservico.
3. Corte so com costura, contrato e rollback escritos. Sem os tres, o corte nao comeca.
4. Encaixe passa por uma camada anticorrupcao. O modelo nao grava direto no sistema de registro. Auth na fronteira, comando idempotente, timeout e falha parcial estao no contrato.
5. Modulo novo nasce com flag desligada. A avaliacao de `si-evals-observability` passa antes de ligar. Rollback e desligar a flag e voltar ao id do artefato anterior.
6. Mudanca de schema sem versao nova do contrato falha o cheque.

## Entradas e saidas

Entrada: sistema alvo, spec, contrato. Saida: fronteira, flag e rollback. Example: flag ligada sem eval e defeito. Error: escrita direta do modelo no ERP.

## Riscos

Acoplamento escondido, rollout sem volta, contrato ambiguo. Falha: pare.

## Verificacao

Contrato versionado, flag, rollback declarado como ensaiado ou `not_rehearsed`. Rubrica >= 9.8.

## Response

Resultado primeiro, depois evidencia, bloqueios e proximo passo. Sem narrar o processo.
