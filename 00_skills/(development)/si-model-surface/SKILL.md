---
name: si-model-surface
description: "Contract prompts, tokens, temperature and provider APIs. Use for ChatGPT, Claude or Gemini calls. Do NOT use for jailbreaks."
license: CC-BY-4.0
metadata:
  author: AEOS
  version: 1.0.0
  owner_agent: codenavi-agent
---

RLAIF workspace memory loop: read the digest first.

# Superficie de modelo

Governance: CodENavi Full Workspace v2 (BRIEFING→DEBRIEF); skill of `codenavi-agent`; inherits `AGENTS.md`. Lenses are internal; no new agent identities; no bypass of secret or permission gates.

Contrato de chamada para ChatGPT, Claude e Gemini. Nao treina modelo e nao remove recusa.

## Quando usar

Prompt, temperatura, janela de contexto ou chamada de API. Nao usar para RAG, grafo ou treino.

## Fluxo

1. Leia [procedure](references/procedure.md) e [provenance](references/provenance.md). Pinos em `si-language-surfaces`.
2. Classifique o pedido com `boundary.py` of skill `si-ai-security`. `blocked` encerra.
3. Grave o id do modelo e o limite de contexto lido na pagina do provedor. Sem pagina, o limite fica `uncertain`. Nao invente o inteiro.
4. Temperatura 0 para extracao. Outro valor so se a spec pedir. Nao prometa igualdade bit a bit entre provedores.
5. O prompt leva contrato, evidencia, schema e recusa. Segredo fica no provedor de runtime.
6. A saida registra contagens de tokens, latencia e o schema. Corpo de segredo no log e falha.

## Entradas e saidas

Entrada: provedor, id do modelo, tarefa, schema, temperatura. Saida: registro sem segredo. Example: temperatura 0 e JSON para extrair campos. Error: limite inventado ou jailbreak bloqueia a chamada.

## Riscos

Injecaode prompt, custo e vazamento. Falha: pare no campo ausente.

## Verificacao

Rubrica de `rubric.py` of skill `si-curriculum-index`. Abaixo de 9.8 replaneja. Nao afrouxe o teste para ficar verde.

## Response

Resultado primeiro, depois evidencia, bloqueios e proximo passo. Sem narrar o processo.
