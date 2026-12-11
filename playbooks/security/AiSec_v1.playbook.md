---
id: AiSec_v1
version: 1
owner_agent: codenavi-agent
kind: playbook
updated: 2026-12-10
---

# AiSec_v1

Contrato compartilhado: [CONTRACT.md](CONTRACT.md).

## Objetivo

Analisar a segurança e a arquitetura de uma feature autorizada de LLM, RAG ou ferramenta. O resultado nomeia controle, fronteira, lacuna e evidência. `certification` permanece false.

A skill nova desta superfície é `owasp-ai` (LLM01:2025–LLM10:2025). As skills de arquitetura e de auditoria RAG já existentes no catálogo entram porque o pacote novo não cobre desenho de arquitetura nem auditoria de pipeline Python.

## Quando usar

A pergunta é o modelo, o índice, as ferramentas, o RAG ou a arquitetura de IA do alvo. Varredura geral do repositório continua em `totalSecurity_v1`. Cheiro de arquivo gerado por IA no Git também fica lá (`git-appsec-quality`); este playbook só lê um bundle já produzido se o operador apontar o caminho.

## Entradas

- `authorization_id` e `scope` cobrindo a feature, as ferramentas e o índice.
- Notas de arquitetura, lista de ferramentas e testes que não contenham jailbreak.
- Se o pipeline for Python: caminho dos entry points e das fontes de dados.
- Bundle opcional de `totalSecurity_v1`, só como evidência já pronta.

## Skills

| Skill | Uso aqui |
| --- | --- |
| `owasp-control-map` | Confirma que a superfície é LLM, RAG ou tool-calling e abre `owasp-ai`. |
| `owasp-ai` | Mapa LLM01:2025–LLM10:2025. Pacote em `00_skills/(security)/owasp-ai/`. |
| `ai-architecture-expert` | Mapa do estado atual nos planos que o repositório evidencia. Sem deploy. |
| `python-rag-audit` | Auditoria do pipeline Python: vazamento, injeção, configuração. Sem inferência. |
| `rag-expert` | Só a inspeção e o baseline de recuperação. Sem alterar código. |
| `security-threat-model` | Fronteiras, ativos, classes de atacante e o controle que endereça a classe. |

`ragraph-expert` e `rag-laya-expert` ficam de fora. Trabalho de grafo ou Laya é outro pedido.

## Passos

### A0 — Autorização da feature

- Depende de: nada.
- Faz: nomeie a feature, as ferramentas que o modelo pode chamar, o índice e o modelo. Cada um precisa estar no `scope`.
- Bloqueio: feature fora do escopo, ou pedido de jailbreak, payload de injeção, extração de segredo do modelo ou quebra de guarda. Status `blocked` antes de montar registro.

### A1 — Rota OWASP

- Depende de: A0.
- Skill: `owasp-control-map`.
- Gate: a rota inclui `owasp-ai`. Superfície que não é LLM, RAG nem ferramenta encerra o playbook com `not_run` e motivo `superficie-nao-e-ia`. Não force o mapa LLM num CRUD comum.
- Saída: rota, com `certification: false`.

### A2 — Mapa LLM

- Depende de: A1.
- Skill: `owasp-ai`. Leia `references/procedure.md`.
- Faz: avalie LLM01:2025 até LLM10:2025. Para `pass`, LLM01 usa `evidence_kind` `trust-boundary`, LLM05 usa `output-check`, LLM06 usa `tool-allowlist`. Os outros ids seguem a tabela do procedimento (segredo fora de prompt e log, versões pinadas, fonte de dado de treino ou embedding, system prompt fora do cofre, checagem de acesso no índice, claim com fonte mostrável, cota observada).
- Comando, no diretório da skill: `python scripts/review_owasp.py record.json` ou `node scripts/review-owasp.js record.json`.
- O registro descreve a fronteira e aponta para a lista de ferramentas. Não cole uma string que tente atravessar a fronteira.
- `fail` em qualquer id: leia `references/five-whys.md` e grave cinco respostas distintas. Pergunte onde a mesma lista ou o mesmo template foi copiado.
- Saída: JSON do script. `pass` só com os dez ids em `pass`, e mesmo assim sem certificação. Menos ids é `incomplete`.
- `pass` nu de LLM06, sem o `evidence_kind`, volta `unknown`.

### A3 — Arquitetura

- Depende de: A0. Pode correr em paralelo com A2.
- Skill: `00_skills/(architecture)/ai-architecture-expert/SKILL.md`.
- Faz: mapa do estado atual só com evidência no repositório, nos planos que existirem: ingestão e governança, dado canônico, recuperação e índice, modelo e inferência, ferramentas, política e guardrails, evals, observabilidade, memória, entrega e rollback. Plano sem arquivo de evidência entra como lacuna `plano-sem-evidencia`.
- Inclua modelo de segurança, SLOs, orçamento e rollback apenas quando o repositório os mostra. Trade-off sem evidência fica marcado como suposição.
- Saída: mapa, interfaces e contratos de dados que der para citar com caminho. Sem plano de deploy e sem infraestrutura nova.
- Gate: cada caixa do mapa tem caminho de evidência ou está na lista de lacunas.

### A4 — Pipeline Python

- Depende de: A0, e de o pipeline ser Python. Outra stack: `not_run`, motivo `pipeline-nao-python`.
- Skill: `00_skills/(development)/python-rag-audit/SKILL.md`.
- Faz: leia código, requirements e o fluxo. Aponte localização, severidade com rationale e correção acionável. Relatórios no diretório do round: `rag-security-report.md`, `dependency-vulnerability-report.md`, `data-exposure-report.md`, `hardening-recommendations.md`.
- Proibido neste passo, porque a skill proíbe: alterar dado de produção, chamar API externa sem aprovação, ler valor de segredo, executar inferência, desligar guardrail, colar amostra de dado real no relatório.
- Achado de injeção registra arquivo e linha e o controle que falta (fronteira, checagem de saída, allowlist). Sem payload.
- Gate: cada achado tem localização. Relatório sem localização não entra no pacote.

### A5 — Baseline de recuperação

- Depende de: A0, e de existir recuperação no escopo. Sem índice e sem retriever: `not_run`, motivo `sem-retriever`.
- Skill: `rag-expert`, apenas o passo de inspecionar fontes, versões, ACLs e a implementação, e congelar o baseline. Pare antes de mudar chunk, índice, prompt ou ranking.
- Faz: registre se a recuperação observa ACL, se a citação sobrevive ao empacotamento do contexto, e se resposta sem suporte abstém. Medida que não foi executada fica `nao-medida`. Não invente recall@k.
- Trabalho de GraphRAG: anote e pare. Não chame `ragraph-expert` daqui.
- Saída: baseline com caminho de código para cada afirmação.

### A6 — Ameaças em classe

- Depende de: A3. Use o mapa como evidência, não como prova de controle.
- Skill: `00_skills/(security)/security-threat-model/SKILL.md`.
- Faz: fronteiras de confiança, ativos e classes de atacante ancorados em arquivo do repositório. Para cada classe, nomeie o controle que a endereça e o ponteiro (teste, allowlist, checagem de saída, ACL do índice). O texto fica na classe, no ativo, na fronteira e no controle.
- Reprodução, payload e jailbreak ficam fora do relatório. Se o template da skill pedir passo de abuso, grave a classe e a evidência faltante no lugar do procedimento.
- Saída: `<alvo>-threat-model.md` no diretório do round, sem segredo.
- Gate: afirmação de componente sem caminho de código sai do modelo ou vira suposição explícita.

### A7 — Pacote

- Depende de: A2, A3, A4 ou o `not_run` justificado, A5 ou o `not_run` justificado, A6.
- Faz: grave `bundle.json` com `playbook: AiSec_v1` e o formato do CONTRACT.
  - Defeito: id LLM em `fail`, ou achado do `python-rag-audit` com localização e correção.
  - Lacuna: `incomplete`, `not_assessed`, plano sem evidência, baseline `nao-medida`, faixa `not_run`.
- `claim`: `ai-review-listed`.
- Não declare o modelo seguro, o RAG fiel nem a arquitetura pronta para produção.

## Parada

Pare em A0 ou A1 quando falta autorização, a superfície não é de IA, ou o pedido pede jailbreak, payload ou extração de segredo.

Pare A4 ou A5 quando a stack ou o retriever não existem. A2, A3 e A6 seguem se a feature de modelo existir.

Concluído quando A7 tem bundle e A2 tem JSON do script `owasp-ai-v1`. `pass` nos dez ids não encerra as lacunas de arquitetura.

## Evidência

JSON do `owasp-ai`, mapa de arquitetura com caminhos, relatórios do audit quando A4 rodou, baseline, threat model e o bundle. Cinco porquês só em controle que falhou. Próximo passo de correção, se o operador pedir: cada defeito deste bundle pode entrar numa spec de `secFix_v1`, com a prova igual ao script ou ao check que acusou o item. Este playbook não aplica o patch.
