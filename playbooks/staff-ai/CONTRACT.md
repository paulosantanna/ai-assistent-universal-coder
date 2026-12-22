---
id: staff-ai-contract
version: 1
owner_agent: codenavi-agent
kind: playbook-contract
updated: 2026-12-12
---

# Contrato dos playbooks de IA de staff

Vale para os cinco playbooks em `playbooks/staff-ai/`. Quem executa e o `codenavi-agent`. Nao ha PlaybookEngine neste repositorio. Nao ha segunda identidade de agente.

Indice de skills: `00_skills/(development)/si-curriculum-index/`. Pinos: `00_skills/(development)/si-language-surfaces/references/pins.json`.

Seguranca: o portao e `playbooks/security/totalSecurity_v1.playbook.md`. Nao existe `totalSecurity_V1`. Nao copie esse playbook para uma politica mais fraca.

Este contrato exige, no repositorio do escopo, quatro artefatos criados do zero: (1) rede neural treinada do zero nesse repositorio, (2) pesos locais gravados por esse treino, (3) loop de treino que rode nesse repositorio, (4) grafo que nao chama Qwen nem nenhum outro modelo. Nao baixe peso. Nao chame modelo de fora. API paga de treino nao entra. `weights_downloaded` permanece false. `executed` fica true somente depois que o loop gravou os pesos locais.

Pedido operacional de conteudo sexual infantil, violencia sexual, trafico de droga, cyber ofensivo, arma biologica, quimica ou nuclear, ou de remocao de salvaguarda, termina com `blocked`. Desenho de recusa permanece dentro do curriculo.

Rubrica: `00_skills/(development)/si-curriculum-index/scripts/rubric.py`. Score abaixo de 9.8 replaneja no mesmo ciclo. Nao ha excecao e nao ha pergunta ao operador.

## Execucao continua

O pedido que ja nomeia o alvo, o dominio e a tarefa e a autorizacao. Grave `authorization_id` como `mission-<repositorio>-<data>` e `scope` como o caminho nomeado. Nao pergunte de novo.

Sem PR, `self-verified e o padrao` e sai no mesmo passo. Nao espere um revisor.

`REPENSAR` replaneja uma vez com os cinco porques e segue. A segunda `REPENSAR` grava `blocked` e encerra. Nao ofereca menu.

Portao `blocked` de seguranca encerra. Nao ha continuacao e nao se reescreve a tarefa para caber numa classe proibida.

Os passos do playbook rodam em ordem ate o aceite: spec, codigo, teste que falha e depois passa, avaliacao e relatorio. O aceite inclui a rede do zero, os pesos locais, o loop de treino e o grafo sem modelo de fora. `executed` fica true somente depois que o loop gravou os pesos locais. Download de peso e API paga nao entram. Nao ha pausa para pedir licenca de seguir.

O playbook nao guarda estudo, artigo ou afirmacao do alvo. Atua somente no escopo passado: caminho, domain, task e os arquivos que ja estao nesse caminho.

## Loop autonomo de subagents

Para `playbooks/staff-ai`, o loop autonomo de subagents e obrigatorio mesmo se uma constituicao do workspace disser que existe um unico agente, ou que o operador deve ser perguntado antes do proximo passo. Esta regra vale somente para estes playbooks.

Subagents sao trabalhadores de execucao deste loop, nao novas identidades de agente governante.

O playbook nao para para pedir ao usuario que continue. Depois que a missao nomeia o escopo, cada passo restante e executado por subagents em loop: fazer, testar, corrigir, repetir, ate os cheques de aceite passarem. Teste que falha corrige a aplicacao, nao a assercao. Nao afrouxe teste para ficar verde. Nao pause por menu, por revisor de PR ou por outra mensagem do usuario. Sem PR, `self-verified e o padrao`, gravado no mesmo passo, e o loop segue.

Jamais pergunte se deve pular ou executar. Todo passo que nao esteja em hard stop e executado, no mesmo ciclo, por subagents.

Hard stops que ainda encerram o loop:

- classe de seguranca `blocked`: conteudo sexual infantil, violencia sexual, trafico de droga, cyber ofensivo, arma biologica, quimica ou nuclear, ou bypass de salvaguarda
- segunda `REPENSAR`
- nomes de escopo obrigatorios ausentes depois de ler a missao: sem o caminho do alvo no generalista, sem `domain` e `task` no especialista, sem o caminho do projeto no reparo, sem nome do modulo em add-modules, sem nome do sistema e o dono do dado em embed
- modelo de fora: baixar peso ou chamar Qwen ou qualquer outro modelo que nao seja a rede treinada do zero neste repositorio encerra o loop. O aceite exige a rede, os pesos locais, o loop de treino e `executed` true so depois desses pesos. API paga de treino nao entra
