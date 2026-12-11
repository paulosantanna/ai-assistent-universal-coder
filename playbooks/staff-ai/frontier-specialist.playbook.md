---
id: siFrontierSpecialist_v1
version: 1
owner_agent: codenavi-agent
kind: playbook
updated: 2026-12-11
---

# Especialista de fronteira

Contrato: [CONTRACT.md](CONTRACT.md). Parametros obrigatorios: `domain` e `task`. Sem os dois, nao ha desenho.

`executed` fica false. A especialidade e uma spec, nao um modelo treinado.

## Portoes

1. `totalSecurity_v1` em `playbooks/security/totalSecurity_v1.playbook.md`, com `authorization_id` e `scope`. Sem isso, `blocked`.
2. `spec-driven` 4.0.0 e, em seguida, `spec-driven-lean` 2.0.0. O primeiro artefato e a spec da especialidade, antes de arquitetura.
3. `the-fool` nessa spec. `REPENSAR` se `domain` ou `task` estiverem vazios, ou se o racional nao existir.
4. `the-judge` no diff, ou `self-verified` quando nao ha PR.
5. `si-sdd` so libera o desenho depois da spec da especialidade congelada.
6. `chromatic-mega-brain` aplica as quatro camadas de aprendizado da instrucao 10-9. Papeis sao lentes.
7. `delegation-auditor` exige policy, scope, capabilities e risk. A lente de dominio nao vira agente.
8. cinco porques em todo create ou update, no modulo `00_skills/(development)/si-sdd/references/five-whys.md`.
9. `staff-tdd-code-builder` cobre o comportamento da especialidade com teste que falha primeiro. Nao afrouxe assercao, nao pule teste e nao faca stub do comportamento sob teste.
10. EDD usa casos do `domain` e da `task`, com limiar na spec, via `si-evals-observability`.
11. Rubrica de `si-curriculum-index` `scripts/rubric.py`. Abaixo de 9.8 replaneja.

## Passos de dominio

### E0 — Especialidade

- Skill: `si-ai-security` `scripts/boundary.py` sobre o texto de `domain` e `task`.
- Saida: `specialty.md` com `domain`, `task`, `non_goals`, `users`, `disallowed`.
- Bloqueio: `boundary` devolve `blocked`. Nao redesenhe a especialidade para caber numa classe proibida.
- Este passo acontece dentro de `spec-driven`, antes de G1. Sem `specialty.md`, G1 nao abre.

### E1 — Desenho minimo

- Skills: `si-llm-algorithms`, `si-data-training`, `si-language-surfaces`.
- Saida: o que o generalista tem e o que esta fora (`non_goals`). Dados so da especialidade, com licenca e eval disjunto.
- Bloqueio: copiar o plano generalista sem cortar `non_goals`.

### E2 — Produto da tarefa

- Skills: `si-rag-stack` ou `si-agent-graphs` ou `si-inference-serving`, as que a spec citar. As outras ficam `absent` com a frase que mostra por que nao entram.
- Saida: um caminho de inferencia e uma avaliacao da tarefa.
- Bloqueio: ferramenta ou indice que a spec nao nomeou.

## Aceite

`specialty.md` anterior ao desenho, `non_goals` nao vazio, `executed: false`, rubrica aceita.
