---
name: si-agent-graphs
description: "Compose LangGraph nodes, LangChain, tools and MCP. Use for agent graphs. Do NOT use for unscoped tools."
license: CC-BY-4.0
metadata:
  author: AEOS
  version: 1.0.0
  owner_agent: codenavi-agent
---

RLAIF workspace memory loop: read the digest first.

# Grafos de agente

Governance: CodENavi Full Workspace v2 (BRIEFING→DEBRIEF); skill of `codenavi-agent`; inherits `AGENTS.md`. Lenses are internal; no new agent identities; no bypass of secret or permission gates.

LangChain 1.6.0 dentro de nos de LangGraph 1.3.2. O grafo e o dono do estado.

## Quando usar

LangChain, LangGraph, ReAct, funcao, saida estruturada, MCP ou memoria de agente. Nao usar para ferramenta fora da allowlist.

## Fluxo

1. Leia [procedure](references/procedure.md) e [provenance](references/provenance.md).
2. O no e um callable. O corpo pode chamar um runnable LangChain. So o retorno do no atualiza o estado.
3. `TranscriptChannel` no release 1.3.2 e beta e nao exportado. O PR 10097 diz que so `InMemorySaver` guarda transcript. Nao use isso como checkpointer de producao.
4. ReAct: razao, ferramenta da allowlist, observacao, parada por resposta final ou teto de passos. Nome fora da lista e defeito, nao um fallback.
5. Chamada de funcao valida o schema antes de executar. Saida estruturada rejeita campo extra.
6. MCP segue a spec `2026-07-28`: pedido autonomo, `server/discover`, sem handshake `initialize`. O pacote PyPI `mcp` 2.3.0 nao foi provado contra essa spec.
7. Memoria de conversa, memoria semantica e cache KV sao tres armazenamentos. Nao os misture.

## Entradas e saidas

Entrada: estado, allowlist, teto, schema. Saida: grafo especificado. Example: ferramenta desconhecida retorna erro de ferramenta. Error: importar `TranscriptChannel` como API estavel.

## Riscos

Ferramenta com efeito colateral, loop, MCP com sessao antiga. Falha: pare.

## Verificacao

Allowlist, teto, schema e rubrica >= 9.8. Sem teste que espera a ferramenta proibida rodar.

## Response

Resultado primeiro, depois evidencia, bloqueios e proximo passo. Sem narrar o processo.
