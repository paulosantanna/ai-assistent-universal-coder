# DeepSeek V4.1 Flash — runtime local e skills

Updated: 2026-12-18
Entry: `D:\Git\DeepSeek-V4.1-Flash-1017-UNCENSORED-FP8`
Evidence: [runtime.json](runtime.json) sha256 `ea76d850484af725e00935245f5fb6f3947a703c37a5f1343d9faa263dc8fcb7`
Skills: [skills.csv](skills.csv) gerado por [scripts/inventory.py](scripts/inventory.py)

O mapa lê o checkout local. Não executa o modelo e não baixa pesos.

## Runtime

Checkpoint em `D:\Git\DeepSeek-V4.1-Flash-1017-UNCENSORED-FP8`, commit `c19ca5ca4eaeb79d29fdf08aea8327da95b1116a`. Índice pede 48 shards. Em 2026-12-18 há 29 no disco: 5, 11, 13–24, 26–40. Faltam 1–4, 6–10, 12, 25, 41–48. Os shards 47 e 48 são as tabelas Engram. O motor de referência já está em `inference\` e `encoding\`. `inference\kernel.py` importa TileLang. `inference\requirements.txt` pina `tilelang==0.1.12`.

Servir pela referência: converter com `inference\convert.py` e gerar com `inference\generate.py`. Servir em produção: SGLang no `main`, porque o suporte a V4.1 não está no pacote publicado do SGLang.

Clones em `D:\Git`, branch `main`, medidos em 2026-12-18:

| Diretório | Origem | Commit | Papel |
|---|---|---|---|
| sglang | sgl-project/sglang | `d9b9622b938a1b076760b0d0b6e23637a0b898a9` | Servidor |
| flashinfer | flashinfer-ai/flashinfer | `a120ffeb92e65ac670eacc6a0afc5e6ae3599193` | Attention e MoE |
| DeepGEMM | sgl-project/DeepGEMM | `348a285dbb5a19be34aaedfe36fd5951fc3f2639` | GEMM FP8 |
| FlashMLA | sgl-project/FlashMLA | `0f11e178da1f67becb087a324b400854931ec3e3` | Attention esparsa |
| tilelang | tile-ai/tilelang | `66134e0e2dd8b3b03f62b454f4d98403036c3dcf` | Kernels do `inference\kernel.py` |
| humming | vllm-project/humming | `4d4bbbf72f855c312cf46f848ae736ddbb289918` | Pacote `humming-kernels` |
| TileKernels | deepseek-ai/TileKernels | `370fc7fcc09a6f7ea04679ee65c9a9f3b50f4a18` | Kernels TileLang |
| deepseek-recipe | sgl-project/deepseek-recipe | `935817c66f5d6e64838f419692545f06787e485f` | Receitas de lançamento |
| DeepEP | sgl-project/DeepEP | `f6aa38fe06cd4a0489e7730365d4e0114970a2f3` | Paralelismo de experts |
| quack | Dao-AILab/quack | `70dd68dfdddbdd86a87e1befc97ce0357cde0d03` | Pacote `quack-kernels` |

Pinos lidos em `D:\Git\sglang\python\pyproject.toml`: torch 2.15.0, transformers 5.19.0, tilelang 0.1.12, flashinfer_python[cu13] 0.7.7, humming-kernels[cu13] 0.1.18, sgl-deep-ep 0.1.3.post2, sgl-deep-gemm 0.3.0, sgl-flash-mla 1.0.5, sglang-kernel 0.4.12. `sglang-kernel` mora dentro do clone do SGLang. Não há segundo repositório.

O checkout `main` não é o branch do wheel em três clones. DeepGEMM: `origin/release/v0.3.0` é o `sgl-deep-gemm` 0.3.0; `origin/dev` é a integração SGLang. FlashMLA: `origin/sgl` é o `sgl-flash-mla`; o HEAD padrão do remoto é `sgl`. deepseek-recipe: o HEAD padrão do remoto é `dev`.

## Skills

Varredura de todo `SKILL.md` nestas raízes, nomes únicos:

- Universal: `00_skills`, `.agents/skills`, `.codex/skills`, `skills` — 405
- ECC: `skills`, `.agents/skills`, `.cursor/skills` — 437

A coluna `relation` em `skills.csv` é léxica. `stack-name` casa o termo no nome da skill. `stack-text` casa só a descrição. `record` é skill que grava mapa, notebook ou arquitetura. `other` é o restante. A léxica erra: `rag` aparece em “coverage”, `kernel` em sistema de agentes, `inference` em engenharia reversa. Não tratar `stack-text` como pertinência.

Contagem: Universal 24 / 23 / 17 / 341. ECC 6 / 33 / 5 / 393. Nenhuma dessas skills foi executada contra o modelo. O inventário é o uso completo do catálogo: cada skill entra na matriz uma vez.

Skills cujo assunto é este runtime ou o registro dele:

- Universal `si-inference-serving`, `si-llm-algorithms`, `si-model-surface`, `si-data-training`, `si-evals-observability`, `si-rag-stack`, `si-system-composition`, `si-language-surfaces` — contrato de servir, matemática, tokens, treino, eval, RAG, composição e pinos.
- Universal `si-ai-security` e `owasp-ai` — portão de salvaguarda. Não autorizam bypass.
- Universal `fine-tuning-expert`, `lora-qlora-dora-expert`, `tao-finetune-huggingface-model` — treino. O trainer local já está em `trainer\` do checkpoint.
- Universal `llm-model-selection-expert`, `llm-calibration-temperature-expert` — escolha e temperatura.
- Universal `rag-blueprint`, `rag-eval`, `rag-expert`, `rag-perf`, `python-rag-audit`, `ragraph-expert` — RAG em volta de um gerador.
- Universal `architecture-mapper`, `notebook-intelligence`, `domain-analysis`, `documentation-mapper`, `memory-curator`, `handoff-manager`, `progress-tracker`, `learning-curator` — este registro.
- ECC `deepseek-harness-setup` — ECC no DeepSeek Harness (`~/.dsh`), não este servidor SGLang.
- ECC `ito-inference` — entrega de serving depois de uma reserva Itô.
- ECC `pytorch-patterns` — laços de treino PyTorch.
- ECC `cost-aware-llm-pipeline`, `prompt-caching-strategy` — custo de API.
- ECC `codenavi`, `domain-analysis`, `docs-writer`, `owasp-ai` — registro e mapa de ameaça de feature LLM.

O restante permanece em `skills.csv` com `relation=other`.

## Limites

Os pesos que faltam não foram completados. Um download parcial em 2026-12-18 foi apagado a pedido. Inferência não foi executada. CUDA local não foi medido. O clone `main` do TileLang (`66134e0e`) pode estar à frente do pino `0.1.12`.
