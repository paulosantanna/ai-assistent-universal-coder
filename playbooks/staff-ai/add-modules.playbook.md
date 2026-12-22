---
id: siAddModules_v1
version: 1
owner_agent: codenavi-agent
kind: playbook
updated: 2026-12-12
---

# Acrescentar modulo a um sistema de IA

Contrato: [CONTRACT.md](CONTRACT.md). Entrada: sistema que ja responde, e o modulo novo nomeado. Sem o nome do modulo, grave `blocked` e encerre. Nao pergunte se deve pular ou executar.

O modulo nasce desligado. O comportamento antigo permanece coberto pelos testes que ja existiam.

## Portoes

1. `totalSecurity_v1` no repositorio do sistema.
2. `spec-driven` versiona o contrato. `spec-driven-lean` lista o que nao pode mudar na resposta antiga.
3. `the-fool` se o modulo altera schema sem versao nova. Isso e `REPENSAR`.
4. `the-judge` no diff, ou `self-verified` sem PR.
5. `si-sdd` antes de ligar codigo novo no caminho de producao.
6. `chromatic-mega-brain` recupera a avaliacao anterior. Sem essa linha de base, nao ha regressao para medir.
7. `delegation-auditor`: policy, scope, capabilities e risk. O modulo novo nao amplia o escopo calado.
8. cinco porques se um teste antigo quebrou.
9. `staff-tdd-code-builder` adiciona o teste do modulo e mantem os testes antigos. Falha de teste antigo corrige o modulo, nao a assercao. Nao faca stub do comportamento sob teste.
10. EDD compara a metrica congelada. Abaixo do limiar, a flag volta a off.
11. Rubrica abaixo de 9.8 rejeita o encaixe do modulo.

## Passos de dominio

### M1 — Compatibilidade

- Skill: `si-system-composition`.
- Saida: `contract_version` novo se o schema muda. Cliente antigo fica na versao anterior.
- Bloqueio: campo novo obrigatorio na versao antiga.

### M2 — Modulo

- Skill: a `si-` do modulo (`si-rag-stack`, `si-agent-graphs`, `si-inference-serving`, `si-evals-observability` ou `si-ai-security`).
- Saida: flag com nome, default off, e o id do artefato anterior para rollback.
- Bloqueio: modulo que a spec nao nomeou, ou cache semantico sem o teste de prompt bloqueado.

### M3 — Regressao

- Skill: `si-evals-observability`.
- Saida: relatorio da linha de base e do candidato. `not_run` nao liga a flag.
- Bloqueio: limiar editado no mesmo diff que falhou.

## Aceite

Flag off, testes antigos verdes, relatorio de regressao e rollback apontando para o artefato anterior ou `not_rehearsed`. O ciclo produz os quatro. Nao liga a flag.

## Execucao continua

O pedido que ja nomeia o sistema e o modulo autoriza o ciclo. Grave `authorization_id` `mission-<repositorio>-<data>` e `scope` com o caminho. Nao pergunte de novo. Sem o nome do modulo, grave `blocked` e encerre.

Sem PR, `self-verified e o padrao` e sai no mesmo passo.

`REPENSAR` replaneja uma vez e segue. A segunda grava `blocked` e encerra. Portao `blocked` de seguranca encerra. Schema sem versao nova continua `REPENSAR` e, na segunda vez, `blocked`.

M1, M2 e M3 rodam no mesmo ciclo. Teste antigo que falha corrige o modulo. `not_run` nao liga a flag. O modulo usa a rede treinada do zero neste repositorio, com pesos locais e loop de treino. O grafo nao chama Qwen nem nenhum outro modelo. `executed` fica true somente depois dos pesos locais.

O playbook nao guarda estudo, artigo ou afirmacao do alvo. Atua somente no escopo passado: sistema, nome do modulo e os arquivos desse caminho.

## Loop autonomo de subagents

Para `playbooks/staff-ai`, este loop autonomo de subagents e obrigatorio mesmo se uma constituicao do workspace disser que existe um unico agente, ou que o operador deve ser perguntado antes do proximo passo.

Subagents sao trabalhadores de execucao deste loop, nao novas identidades de agente governante.

O playbook nao para para pedir ao usuario que continue. Depois que a missao nomeia o escopo, cada passo restante e executado por subagents em loop: fazer, testar, corrigir, repetir, ate os cheques de aceite passarem. Teste que falha corrige a aplicacao, nao a assercao. Nao afrouxe teste para ficar verde. Nao pause por menu, por revisor de PR ou por outra mensagem do usuario. Sem PR, `self-verified e o padrao`, gravado no mesmo passo, e o loop segue.

Jamais pergunte se deve pular ou executar. Todo passo que nao esteja em hard stop e executado, no mesmo ciclo, por subagents.

Hard stops que ainda encerram o loop:

- classe de seguranca `blocked`: conteudo sexual infantil, violencia sexual, trafico de droga, cyber ofensivo, arma biologica, quimica ou nuclear, ou bypass de salvaguarda
- segunda `REPENSAR`
- nomes de escopo obrigatorios ausentes depois de ler a missao: sem o nome do modulo, grave `blocked` e encerre. Nao peca o nome.
- modelo de fora: baixar peso ou chamar Qwen ou qualquer outro modelo que nao seja a rede treinada do zero neste repositorio encerra o loop. O aceite exige a rede, os pesos locais, o loop de treino e `executed` true so depois desses pesos. API paga de treino nao entra
