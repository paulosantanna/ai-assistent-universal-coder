---
id: siFrontierGeneralist_v1
version: 1
owner_agent: codenavi-agent
kind: playbook
updated: 2026-12-11
---

# Generalista de fronteira

Contrato: [CONTRACT.md](CONTRACT.md). Indice: `00_skills/(development)/si-curriculum-index/SKILL.md`.

Plano para construir um modelo generalista proprietario. `executed` fica false. Nenhum peso e baixado e nenhum treino e disparado.

## Portoes

1. `totalSecurity_v1` em `playbooks/security/totalSecurity_v1.playbook.md`, com `authorization_id` e `scope`. Sem isso, `blocked`.
2. `spec-driven` 4.0.0 e, em seguida, `spec-driven-lean` 2.0.0, no alvo, antes de qualquer skill de construcao.
3. `the-fool` na decisao de arquitetura. So `SEGUIR` ou `SEGUIR COM AJUSTE` segue. `REPENSAR` para.
4. `the-judge` no diff, ou `self-verified` quando nao ha PR.
5. `si-sdd` confirma que a especificacao, a critica e o juiz aconteceram antes do desenho detalhado.
6. `chromatic-mega-brain` aplica as quatro camadas de aprendizado da instrucao 10-9. Papeis sao lentes.
7. `delegation-auditor` exige policy, scope, capabilities e risk para cada lente de staff. Nao crie agente.
8. cinco porques em todo create ou update, no modulo `00_skills/(development)/si-sdd/references/five-whys.md`.
9. `staff-tdd-code-builder` escreve o teste que falha. A correcao e na aplicacao. Nao afrouxe assercao, nao pule teste e nao faca stub do comportamento sob teste.
10. EDD congela dataset, metrica e limiar em `si-evals-observability` antes de alegar qualidade.
11. A rubrica de `si-curriculum-index` `scripts/rubric.py` precisa ficar em 10.0. Abaixo de 9.8 o caminho e rejeitado e replanejado.

## Passos de dominio

Dependem dos onze portoes.

### G1 — Superficies

- Skills: `si-language-surfaces`, `si-model-surface`.
- Saida: Python escolhido (3.15.3 ou o 3.14 das imagens vLLM, um dos dois), rustc 1.100.1, e o registro de chamada sem segredo.
- Bloqueio: pino `uncertain` usado como versao.

### G2 — Algoritmo e dados

- Skills: `si-llm-algorithms`, `si-data-training`.
- Saida: bloco com fonte `verified` ou `uncertain`, ledger de dados, objetivo de pre-treino e de pos-treino, LoRA so se a spec trouxer rank, alpha, dropout e modulos. `executed: false`.
- Bloqueio: descrever DeepSeek-V4.1 ou afirmar que um SSM substituiu o Transformer.

### G3 — Servir, recuperar, agente

- Skills: `si-inference-serving`, `si-rag-stack`, `si-agent-graphs`.
- Saida: spec de vLLM com CUDA do release separada da CUDA do PyTorch, indice unico, citacao, allowlist de ferramentas, MCP na spec 2026-07-28.
- Bloqueio: `TranscriptChannel` importado como API estavel.

### G4 — Avaliacao, seguranca, composicao

- Skills: `si-evals-observability`, `si-ai-security`, `si-system-composition`.
- Saida: relatorio `not_run` se o modelo nao rodou, fronteira de deploy, flag do primeiro corte se houver corte.
- Bloqueio: `not_run` marcado como passe, ou classe bloqueada virando exemplo de cumprimento.

## Aceite

Pacote `.specs/` do alvo com os quatro passos, rubrica aceita, `executed: false`. Proximo passo, se Paulo pedir execucao de treino, e outra missao. Este playbook nao a inclui.
