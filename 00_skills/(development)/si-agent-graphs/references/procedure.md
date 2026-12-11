# Grafo, ferramenta e MCP

Pinos: LangChain 1.6.0, langchain-core 1.9.4, LangGraph 1.3.2, spec MCP `2026-07-28`, pacote PyPI `mcp` 2.3.0 sem prova de compatibilidade.

## No com LangChain

O no e um callable registrado pelo builder da documentacao 1.3.2, aberta antes de copiar o metodo. Dentro do callable, um runnable LangChain pode rodar. O unico jeito de mudar o estado e o valor devolvido pelo no. O runnable nao grava checkpoint.

Visao geral lida em 2026-12-11: agentes LangChain sao construidos sobre LangGraph. Fonte: https://reference.langchain.com/python/langgraph

## TranscriptChannel

Release 1.3.2 e o PR 10097: canal beta, nao exportado, e o texto do PR diz que so `InMemorySaver` persiste transcript. Postgres e SQLite, no mesmo texto, nao. Nao importe o simbolo como API estavel e nao o use em producao neste curriculo.

## ReAct e ferramentas

Estado minimo: `messages`, `steps`, `tool_allowlist`, `step_budget`. A cada passo a ferramenta precisa estar na lista. Fora da lista, o no devolve erro de ferramenta e nao executa fallback. Estouro de `step_budget` para com `stopped: budget`.

Chamada de funcao: valide o schema, depois execute. Saida estruturada: rejeite campo que o schema nao declara.

## MCP

Pedido carrega a versao no `_meta`, chave `io.modelcontextprotocol/protocolVersion`, como a pagina de versionamento descreve. `server/discover` existe. Nao desenhe handshake `initialize` nem header `Mcp-Session-Id` para a spec 2026-07-28. Servidor antigo 2025-11-25 e compatibilidade a parte, citada na mesma pagina, e nao e o desenho novo.

## Memoria

Tres chaves distintas: `transcript`, `semantic_memory`, `kv_cache`. Retencao e prazo ficam na spec. Escrita de memoria passa pelo pre-filtro de seguranca.

## Falhas

- Ferramenta fora da lista executada.
- Import de `TranscriptChannel`.
- MCP desenhado com sessao obrigatoria da spec nova.

Aceite: allowlist, teto, schema e as tres memorias separadas.
