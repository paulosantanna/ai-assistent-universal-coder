# SDD — procedimento

Ordem fixa. Pular um item reprova o caminho, mesmo que o codigo exista.

1. `totalSecurity_v1` em `playbooks/security/totalSecurity_v1.playbook.md` ja concluiu com autorizacao, ou esta skill para.
2. `spec-driven-lean` 2.0.0 congela obrigacoes e cheques. `spec-driven` 4.0.0 faz Specify, Design, Tasks. Os dois rodam antes de codigo. Scripts deles, nao um atalho local.
3. `the-fool` recebe a decisao, o racional, as alternativas e a reversibilidade. Sem racional, o veredito e `REPENSAR`.
4. `the-judge` so publica review se houver PR. Revisao local sem PR e `self-verified`.
5. `staff-tdd-code-builder` escreve o teste que falha. A correcao e na aplicacao.
6. EDD: grave o id do dataset, a metrica e o limiar em `si-evals-observability` antes do diff que alega qualidade. `not_run` nao conta como passe.
7. Cinco porques em [five-whys](five-whys.md).
8. Rubrica de `si-curriculum-index` `scripts/rubric.py`. Score abaixo de 9.8 volta ao passo 2.

`the-jury` e uma lente opcional quando a decisao pede painel. Nao e portao deste curriculo.

Schema minimo da decisao: `decision`, `rationale`, `alternatives`, `reversibility`, `fool_verdict`. Campo vazio bloqueia o build.

Falha: teste verde escrito depois do codigo e apresentado como TDD. Reabra o teste contra o comportamento antigo ou descarte a alegacao de TDD.
