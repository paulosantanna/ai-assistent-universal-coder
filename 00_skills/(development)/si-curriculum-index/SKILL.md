---
name: si-curriculum-index
description: "Map the iceberg curriculum onto si- skills and reject gaps. Use for the staff AI index. Do NOT use to train a model."
license: CC-BY-4.0
metadata:
  author: AEOS
  version: 1.0.0
  owner_agent: codenavi-agent
---

RLAIF workspace memory loop: read the digest first.

# Indice do curriculo

Governance: CodENavi Full Workspace v2 (BRIEFING→DEBRIEF); skill of `codenavi-agent`; inherits `AGENTS.md`. Lenses are internal; no new agent identities; no bypass of secret or permission gates.

Um indice para o iceberg e para as lacunas de staff. Nao e um segundo curriculo.

## Quando usar

Cobertura do diagrama, rubrica 9.8 ou roteamento entre skills `si-`. Nao usar para treinar.

## Fluxo

1. Leia [diagram.json](references/diagram.json), [procedure](references/procedure.md) e [provenance](references/provenance.md).
2. Rode `python -m unittest test_curriculum.py` em `scripts/`.
3. `coverage.py` exige 38 rotulos mapeados para pastas `si-` que existem. Lacuna sem registo reprova.
4. `rubric.py` tem 10 cheques booleanos. 10.0 passa. 9.0 fica abaixo de 9.8 e replaneja. Nao ha meio cheque.
5. Os quatro eixos de delegacao sao os de `delegation-auditor`: policy, scope, capabilities e risk. `chromatic-mega-brain` nao nomeia "quatro pilares". As quatro camadas de aprendizado estao na instrucao 10-9 e sao outro contrato.
6. Papeis de staff sao lentes e contratos de delegacao. Nao crie identidade de agente.

## Entradas e saidas

Entrada: diagrama ou checklist. Saida: mapa e score. Example: pilula sem skill reprova a cobertura. Error: score 9.0 aceito.

## Riscos

Dois indices divergentes. O canonico e este pacote. Falha: pare se a pasta citada nao existe.

## Verificacao

`test_curriculum.py` verde. Playbooks em `playbooks/staff-ai/` apontam para ca.

## Response

Resultado primeiro, depois evidencia, bloqueios e proximo passo. Sem narrar o processo.
