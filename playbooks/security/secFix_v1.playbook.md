---
id: secFix_v1
version: 1
owner_agent: codenavi-agent
kind: playbook
updated: 2026-12-10
---

# secFix_v1

Contrato compartilhado: [CONTRACT.md](CONTRACT.md). Varredura: [totalSecurity_v1.playbook.md](totalSecurity_v1.playbook.md).

## Objetivo

Pegar os defeitos de um `bundle.json` do `totalSecurity_v1`, corrigir cada um com especificação própria, varrer de novo e repetir enquanto ainda houver defeito novo ou defeito antigo. Lacuna não vira patch inventado.

## Quando usar

Existe alvo autorizado e um pedido para corrigir o que a varredura encontrou. Sem bundle, o primeiro passo é executar `totalSecurity_v1`.

## Entradas

- O mesmo `authorization_id` e o mesmo `scope` da varredura.
- Caminho do `bundle.json` da rodada anterior, ou a ordem de produzir a rodada 1.
- Permissão de editar o projeto alvo. Commit e publicação continuam sob autorização explícita da sessão; este playbook não commita sozinho.

## Skills de cada defeito

As quatro abaixo se aplicam a cada especificação, nesta ordem. São lentes do `codenavi-agent`, não agentes novos.

| Ordem | Skill | Função nesta correção |
| --- | --- | --- |
| 1 | `spec-driven-lean` 2.0.0 | Congela a obrigação observável e o check com prova. |
| 2 | `spec-driven` 4.0.0 | Specify, Design quando a fronteira muda, Tasks e Execute da mesma obrigação. |
| 3 | `the-fool` | Ataca essa especificação antes do código. Veredito SEGUIR, SEGUIR COM AJUSTE ou REPENSAR. |
| 4 | `the-judge` | Julga o diff dessa especificação contra as provas dela. |

A varredura de confirmação é de novo `totalSecurity_v1`, com as onze skills, no mesmo escopo.

## Laço

```text
bundle ausente → totalSecurity_v1 (rodada 1)
para cada item em open (defeito, não avaliado, not_run, truncado, cache):
  lean → spec-driven → the-fool → (build se SEGUIR) → the-judge
todas as specs da rodada julgadas → totalSecurity_v1 de novo
item aberto restante ou item novo → nova rodada
open vazio → parar em round-clear
```

Uma spec pode fechar vários ids quando cada id tem critério EARS e comando de prova próprios. Profundidade: ler o procedimento da skill, produzir o `evidence_kind` exigido e o teste ou a captura. `unknown` e `not_assessed` não fecham a rodada.

Limites do laço, para não girar sem mudança de evidência:

- A mesma `fingerprint` depois de duas rodadas em que o código dela foi de fato alterado: pare essa spec e entregue ao operador.
- Cinco rodadas com item ainda aberto: pare e entregue a lista sobrevivente.

## Passos por defeito

Identificador da feature, no `.specs/` do projeto alvo: `secfix-<authorization_id>-<defect.id>-r<N>`. Passe `--root` quando o cwd não for o alvo. Não use `scripts/` da raiz deste workspace no lugar dos scripts da skill.

### F0 — Triagem do item

- Depende de: bundle da rodada.
- Faz: todo item em `open` entra no laço. Defeito sem `safe_direction` continua aberto até a direção ser escrita a partir da evidência, não de memória.
- CVE: a versão corrigida tem de estar na evidência (advisory ou registro). Sem versão, o item fica lacuna `no_fix`. `cve-cvss-exposure-map` não aplica patch; a spec só pode nomear a versão que a evidência já trouxe. Atualização de dataset fica fora deste playbook (`cve-advisory-sync`).
- Credencial: a spec manda remover o material do tree e rotacionar no provedor. O valor não aparece na spec.
- Gate: o item é defeito com direção segura, ou foi reclassificado.

### F1 — spec-driven-lean

- Depende de: F0.
- Skill: `00_skills/(development)/spec-driven-lean/SKILL.md`. Leia o contrato 2.0.0 e `references/plan.md` e `references/checks.md` antes de escrever.
- Faz: Plan → Checks. A obrigação observável é: rodar de novo o script que produziu o defeito e não encontrar esta `fingerprint`. O check cita o comando real (o mesmo `python` ou `node` da skill de segurança) e o resultado esperado. Não afrouxe permissão, TLS, scanner, lockfile ou condição IAM para o check passar.
- Saída: plano e checks em `.specs/` do alvo.
- Gate: `validate_plan.py` e `validate_checks.py` da skill, com o `--root` do alvo. Falha de gate bloqueia F2.

### F2 — spec-driven

- Depende de: F1 no mesmo defeito.
- Skill: `00_skills/(development)/spec-driven/SKILL.md`. Leia o contrato 4.0.0 e a fase que for escrever.
- Faz: Specify com critério EARS amarrado ao mesmo check de F1. Design só quando a correção muda fronteira de confiança ou interface de módulo; correção local não ganha documento de arquitetura. Tasks atômicas dessa spec. Ainda não implemente: Execute espera F3.
- Saída: specify e tasks. Design só se a condição acima for verdadeira.
- Gate: `validate_spec.py` e `validate_tasks.py`. Critério sem prova bloqueia.

### F3 — the-fool

- Depende de: F1 e F2 escritos, código ainda sem o patch desse defeito.
- Skill: `00_skills/(decision-making)/the-fool/SKILL.md`.
- Entrada do pacote: decisão (a correção escolhida), rationale (`safe_direction` ou `safe_fix` mais o caminho da evidência), alternativa descartada (desligar o controle que acusou o defeito) e reversibilidade (reverter só os arquivos dessa spec).
- Faz: pré-mortem e ataque a essa especificação. Critique apenas. Sem edição de código.
- Saída: veredito em PT-BR.
- Gate: `SEGUIR` libera F4. `SEGUIR COM AJUSTE` volta a F1/F2 com o ajuste escrito e roda F3 outra vez. `REPENSAR` bloqueia o build. Segundo `REPENSAR` no mesmo defeito entrega o item ao operador.
- Rationale ausente: o fool devolve `REPENSAR` por base faltante. Não invente argumento para derrotar a spec.

### F4 — Implementar

- Depende de: F3 em `SEGUIR`, ou `SEGUIR COM AJUSTE` já reescrito e reaprovado.
- Skills: Execute de `spec-driven` (`references/implement.md`) e Build de `spec-driven-lean` (`references/build.md`), na mesma feature.
- Faz: a mudança mínima que torna o check verdadeiro. A direção é a `safe_direction` / `safe_fix` já registrada. Não desligue verificação TLS, scanner, protection de branch nem condição IAM para obter pass.
- Gate: as provas da spec no HEAD atual (`check_proofs.py` de cada skill). Prova que não rodou não conta. Falha de prova volta ao código dessa spec, sem editar o check para enfraquecê-lo.

### F5 — the-judge

- Depende de: F4 com provas executadas.
- Skill: `00_skills/(quality)/the-judge/SKILL.md`.
- Faz: julgue só o diff desta spec. Rode os checks do repositório que a skill manda rodar, com evidência. Veredito `APPROVE`, `COMMENT` ou `REQUEST_CHANGES`.
- Publicação: o review único no GitHub só existe quando há PR autorizado que contém esta spec. Sem PR, grave o veredito local e marque `github_review: not_posted`. Não invente URL de review. Isso é auto verificação: rotule `self-verified`. Não chame de revisão independente.
- Gate: `REQUEST_CHANGES` impede o fim da spec. Corrija dentro da mesma feature e repita F5. `APPROVE` ou `COMMENT` sem finding aberto fecha a spec desta rodada.
- A skill não serve para “consertar o CI” no lugar da spec. Finding de CI vira defeito desta spec ou item novo no próximo bundle.

## Fecho da rodada

### R1 — Varredura de novo

- Depende de: toda spec da rodada passou por F5, ou foi entregue ao operador em F3.
- Skill: `totalSecurity_v1` inteiro, mesmo `authorization_id` e mesmo `scope`.
- Saída: `round-<N+1>/bundle.json`.
- Gate: o bundle novo existe e cada superfície do escopo tem faixa. Comparar só contagem, sem olhar ids, não fecha a rodada.

### R2 — Comparar

- Depende de: R1.
- Faz: diff por `id` e por `fingerprint`.
  - id ausente no bundle novo: fechado, desde que a prova de F4 tenha rodado no HEAD desta rodada.
  - mesma fingerprint: permanece. Segunda ocorrência após patch real para e escala.
  - id novo: entra na rodada seguinte com feature nova (`-r<N+1>`). Não estique a spec velha para cobrir achado novo.
  - item aberto novo ou antigo: nova spec.
- `open` vazio: pare. `claim` do bundle final: `round-clear`. Não escreva certificação, “sem achado de segurança” nem “pentest limpo”.
- Item restante ou novo, dentro dos limites do laço: nova rodada desde F0.

## Parada

Pare o playbook quando:

- `totalSecurity_v1` volta `blocked` (autorização ou pedido de exploit);
- uma prova obrigatória não tem Python, Git ou o script da skill;
- F3 escala, ou a fingerprint não muda depois de dois patches, ou a quinta rodada ainda tem defeito;
- o operador não autorizou edição do alvo.

Pare só aquele defeito quando a evidência não traz versão corrigida ou direção segura. Os outros defeitos continuam.

Concluído só com bundle da última varredura, `open` vazio, provas apontando para o HEAD e o rótulo `round-clear`.

## Evidência

Por defeito: caminhos em `.specs/`, veredito do fool, exit das provas, veredito do judge, `github_review` posted ou `not_posted`. Por rodada: caminho do bundle e o diff de ids. Segredo em qualquer um desses arquivos: apague, rotacione, e o round não fecha.
