---
name: si-sdd
description: "Run spec-driven, lean, fool, judge and evals before a build. Use for SDD. Do NOT use to skip a failing test."
license: CC-BY-4.0
metadata:
  author: AEOS
  version: 1.0.0
  owner_agent: codenavi-agent
---

RLAIF workspace memory loop: read the digest first.

# SDD

Governance: CodENavi Full Workspace v2 (BRIEFING→DEBRIEF); skill of `codenavi-agent`; inherits `AGENTS.md`. Lenses are internal; no new agent identities; no bypass of secret or permission gates.

Nao havia skill SDD no formato TLC em 2026-12-11. Esta skill compoe as skills reais. Nao as substitui.

## Quando usar

Antes de criar ou alterar um sistema de IA do curriculo `si-`. Nao usar para pular teste vermelho.

## Fluxo

1. Confirme que `totalSecurity_v1` ja passou. Se nao passou, pare. Leia [procedure](references/procedure.md), [five-whys](references/five-whys.md) e [provenance](references/provenance.md).
2. Rode `spec-driven` e `spec-driven-lean` antes de codigo. Artefatos em `.specs/` do alvo.
3. `the-fool` no pacote da decisao. So `SEGUIR` ou `SEGUIR COM AJUSTE` libera build. `REPENSAR` para.
4. `the-judge` no diff. Sem PR, aplique as regras de evidencia no local e marque `self-verified`. Nao poste review sem PR.
5. TDD por `staff-tdd-code-builder`: teste primeiro. Falha corrige a aplicacao. Nao afrouxe assercao, nao pule teste, nao substitua o comportamento sob teste por stub.
6. EDD, definido nesta skill: avaliacao congelada antes da mudanca. O repositorio nao tinha outro sentido para EDD.
7. Cinco porques em todo create ou update. Rubrica abaixo de 9.8 replaneja.

## Entradas e saidas

Entrada: pedido, alvo, decisao. Saida: spec, veredito, testes. Example: teste vermelho leva a correcao do codigo. Error: teste escrito para ja passar.

## Riscos

Auto-revisao chamada de independente. Falha: pare e marque `self-verified` se for o caso.

## Verificacao

Gates citados existem no disco e a rubrica aceita. Abaixo de 9.8 nao ha excecao.

## Response

Resultado primeiro, depois evidencia, bloqueios e proximo passo. Sem narrar o processo.
