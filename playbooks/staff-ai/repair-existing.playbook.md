---
id: siRepairExisting_v1
version: 1
owner_agent: codenavi-agent
kind: playbook
updated: 2026-12-11
---

# Reparar um projeto de IA

Contrato: [CONTRACT.md](CONTRACT.md). Entrada: caminho do projeto e a lista de defeitos observados. Sem defeito observado, o playbook so diagnostica. Nao reescreve.

## Portoes

1. `totalSecurity_v1` em `playbooks/security/totalSecurity_v1.playbook.md` no repositorio autorizado.
2. `spec-driven` 4.0.0 abre uma spec por defeito. `spec-driven-lean` 2.0.0 congela o cheque desse defeito. Lacuna nao vira patch.
3. `the-fool` em cada spec de defeito. Corte de servico sem racional recebe `REPENSAR`.
4. `the-judge` no diff de cada correcao, ou `self-verified` sem PR.
5. `si-sdd` impede correcao antes desses artefatos.
6. `chromatic-mega-brain` carrega falhas anteriores do projeto antes de propor estrutura.
7. `delegation-auditor` limita a lente ao defeito e ao escopo. policy, scope, capabilities e risk.
8. cinco porques no defeito, causas distintas, modulo `si-sdd/references/five-whys.md`.
9. `staff-tdd-code-builder` reproduz o defeito com um teste que falha. O teste novo nao enfraquece o antigo. Nao faca stub do comportamento sob teste.
10. EDD roda a avaliacao que ja existia. Se nao existia, `si-evals-observability` cria o conjunto e marca a linha de base antes do patch. Queda abaixo do limiar reverte o patch.
11. Rubrica abaixo de 9.8 rejeita o plano de reparo.

## Passos de dominio

### R1 — Diagnose

- Skill: `si-system-composition`.
- Saida: lista de processos, donos de dados e o rotulo monolito ou servicos, com o arquivo que prova.
- Bloqueio: rotulo sem arquivo.

### R2 — Corte

- So se a spec do defeito nomear `seam`, `contract_version` e `rollback`.
- Caso contrario o codigo permanece no processo atual e o defeito se corrige la.
- Bloqueio: microservico criado porque o desenho "fica mais limpo".

### R3 — Correcao

- Skills: a `si-` que o defeito citar (`si-rag-stack`, `si-agent-graphs`, `si-inference-serving`, `si-ai-security`).
- Saida: patch do defeito, teste que antes falhava, avaliacao sem regressao.
- Bloqueio: arquivo fora da spec alterado. Reverter esse arquivo.

## Aceite

Cada defeito tem spec, teste vermelho reproduzido e depois verde pela correcao, e diagnose escrita. Corte sem os tres campos nao aconteceu.
