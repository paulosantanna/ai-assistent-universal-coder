# RAG

Helpers em `scripts/retrieval.py`. Teste em `scripts/test_retrieval.py`.

## Ingestao

`source_url`, `license`, `content_hash`, `retrieved_at`. Documento sem licenca nao entra no indice.

## Corte

`chunk_chars(text, size, overlap)` e o baseline. `overlap >= size` levanta `ValueError`. Corte por embedding e outra spec: nome do modelo, dimensao, e o fato de que `sentence-transformers` 6.3.0 nao escolhe esse modelo.

## Indice

Escolha um: Pinecone client 10.3.0, qdrant-client 1.20.1, chromadb 1.5.9, faiss-cpu 1.16.1. A versao do servidor Qdrant nao foi lida. `faiss-gpu` e `uncertain`. Dois clientes no mesmo indice reprovam a spec.

Nao cole chamada desses clientes. Abra a pagina do pino antes do import.

## Hibrido e reordenacao

`reciprocal_rank_fusion` soma 1/(k+rank), k positivo, sem id repetido na mesma lista. Empate ordena pelo id. Reordenacao declara `reranker_id` e nao apaga `chunk_ids`.

## Grafo e citacao

Entidade e aresta tem schema. Pacote `graphrag` sem versao: nao instale. `citation_map` falha se uma frase `kind=fact` nao tem `chunk_ids`.

LlamaIndex 0.14.26 pode orquestrar retrieval. Sem assinatura copiada. Se o no de LangGraph chamar essa funcao, o estado continua no grafo (`si-agent-graphs`).

## Falhas

- Fato sem chunk.
- k <= 0.
- Indice com documento sem hash.

Aceite: unittest verde e um indice nomeado.
