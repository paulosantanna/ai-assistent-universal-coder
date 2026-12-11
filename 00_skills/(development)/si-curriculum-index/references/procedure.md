# Procedimento do indice

Canonico: [diagram.json](diagram.json). Nao duplique a lista em outro curriculo no ECC.

## Agrupamento

| Skill | O que absorve |
| --- | --- |
| si-model-surface | ChatGPT, Claude, Gemini, engenharia de prompts, tokens e contexto, temperatura, chamadas de API |
| si-language-surfaces | Python, e Rust que o diagrama nao mostra |
| si-llm-algorithms | atencao, BPE, Transformer, MoE, variantes verificadas |
| si-data-training | Hugging Face, LoRA/QLoRA, dados, pre-treino, pos-treino |
| si-inference-serving | FastAPI, streaming, quantizacao, vLLM, caches, kernels CUDA |
| si-rag-stack | embeddings, RAG, segmentacao, Pinecone, Qdrant, Chroma, FAISS, LlamaIndex, reordenacao, GraphRAG, busca hibrida, citacao |
| si-agent-graphs | LangChain, LangGraph, funcoes, saida estruturada, ReAct, MCP, memoria de agente |
| si-evals-observability | RAGAS, Langfuse, regressao |
| si-ai-security | salvaguardas, totalSecurity_v1, owasp-ai |
| si-system-composition | monolito, servicos, encaixe, flag, rollback |
| si-sdd | spec-driven, spec-driven-lean, the-fool, the-judge, TDD, EDD |

## Delegacao

`chromatic-mega-brain` `references/instructions/10-9-four-learning-layers.md` tem quatro camadas: entendimento, conhecimento negativo, conhecimento positivo, aprendizado continuo.

`delegation-auditor` valida delegacao contra policy, scope, capabilities e risk. Sao os quatro eixos reais. O arquivo de hierarquia cromatica lista papeis; o SKILL.md vigente manda trata-los como lentes de `codenavi-agent`.

## Lacunas

A lista `gaps` em `diagram.json` e a lista fechada. Acrescentar lacuna edita esse JSON e o teste de cobertura continua exigindo 38 pilulas.

## Aceite

`coverage.py` com `ok: true` e rubrica 10.0 no checklist completo.
