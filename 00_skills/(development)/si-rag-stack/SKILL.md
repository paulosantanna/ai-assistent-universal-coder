---
name: si-rag-stack
description: "Specify ingestion, indexes, hybrid search and citations. Use for RAG or GraphRAG. Do NOT use for injection payloads."
license: CC-BY-4.0
metadata:
  author: AEOS
  version: 1.0.0
  owner_agent: codenavi-agent
---

RLAIF workspace memory loop: read the digest first.

# RAG

Governance: CodENavi Full Workspace v2 (BRIEFING→DEBRIEF); skill of `codenavi-agent`; inherits `AGENTS.md`. Lenses are internal; no new agent identities; no bypass of secret or permission gates.

Ingestao, corte, indice, fusao, reordenacao, grafo e citacao. RAGAS fica em `si-evals-observability`.

## Quando usar

Embeddings, segmentacao, Pinecone, Qdrant, Chroma, FAISS, LlamaIndex, busca hibrida ou GraphRAG. Nao usar para payload de injecao.

## Fluxo

1. Leia [procedure](references/procedure.md) e [provenance](references/provenance.md).
2. Rode `python -m unittest test_retrieval.py` em `scripts/`. Falha corrige o helper.
3. Cada documento tem licenca, URL, hash e data. Corte baseline e `chunk_chars`. Corte semantico e outra spec e nomeia o embedder. `sentence-transformers` 6.3.0 nao escolhe o modelo.
4. Um indice por spec: Pinecone 10.3.0, `qdrant-client` 1.20.1, chromadb 1.5.9 ou faiss-cpu 1.16.1. `faiss-gpu` esta `uncertain`.
5. Busca hibrida funde listas com `reciprocal_rank_fusion`. Reordenacao e um segundo estagio com id proprio. Ela nao apaga a citacao.
6. GraphRAG exige schema de entidade e aresta. A biblioteca `graphrag` nao tem pino. Toda frase factual aponta `chunk_ids` ou falha em `citation_map`.

## Entradas e saidas

Entrada: corpus, indice escolhido, k da fusao. Saida: contrato de recuperacao. Example: fato sem chunk falha. Error: dois clientes no mesmo indice, ou k <= 0.

## Riscos

Trecho de outra licenca, citacao falsa, injecao no documento. Falha: pare.

## Verificacao

Testes do helper, mapa de citacao e rubrica >= 9.8.

## Response

Resultado primeiro, depois evidencia, bloqueios e proximo passo. Sem narrar o processo.
