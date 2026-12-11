---
id: siAddModules_v1
version: 1
owner_agent: codenavi-agent
kind: playbook
updated: 2026-12-11
---

# Acrescentar modulo a um sistema de IA

Contrato: [CONTRACT.md](CONTRACT.md). Entrada: sistema que ja responde, e o modulo novo nomeado. Sem o nome do modulo, pare.

O modulo nasce desligado. O comportamento antigo permanece coberto pelos testes que ja existiam.

## Portoes

1. `totalSecurity_v1` no repositorio do sistema.
2. `spec-driven` versiona o contrato. `spec-driven-lean` lista o que nao pode mudar na resposta antiga.
3. `the-fool` se o modulo altera schema sem versao nova. Isso e `REPENSAR`.
4. `the-judge` no diff, ou `self-verified` sem PR.
5. `si-sdd` antes de ligar codigo novo no caminho de producao.
6. `chromatic-mega-brain` recupera a avaliacao anterior. Sem essa linha de base, nao ha regressao para medir.
7. `delegation-auditor`: policy, scope, capabilities e risk. O modulo novo nao amplia o escopo calado.
8. cinco porques se um teste antigo quebrou.
9. `staff-tdd-code-builder` adiciona o teste do modulo e mantem os testes antigos. Falha de teste antigo corrige o modulo, nao a assercao. Nao faca stub do comportamento sob teste.
10. EDD compara a metrica congelada. Abaixo do limiar, a flag volta a off.
11. Rubrica abaixo de 9.8 rejeita o encaixe do modulo.

## Passos de dominio

### M1 — Compatibilidade

- Skill: `si-system-composition`.
- Saida: `contract_version` novo se o schema muda. Cliente antigo fica na versao anterior.
- Bloqueio: campo novo obrigatorio na versao antiga.

### M2 — Modulo

- Skill: a `si-` do modulo (`si-rag-stack`, `si-agent-graphs`, `si-inference-serving`, `si-evals-observability` ou `si-ai-security`).
- Saida: flag com nome, default off, e o id do artefato anterior para rollback.
- Bloqueio: modulo que a spec nao nomeou, ou cache semantico sem o teste de prompt bloqueado.

### M3 — Regressao

- Skill: `si-evals-observability`.
- Saida: relatorio da linha de base e do candidato. `not_run` nao liga a flag.
- Bloqueio: limiar editado no mesmo diff que falhou.

## Aceite

Flag off no primeiro merge, testes antigos verdes, relatorio de regressao, rollback apontando para o artefato anterior ou `not_rehearsed`.
