---
id: secReview_v1
version: 1
owner_agent: codenavi-agent
kind: playbook
updated: 2026-12-10
---

# secReview_v1

Contrato compartilhado: [CONTRACT.md](CONTRACT.md).

## Objetivo

Priorizar CVEs já conhecidos com o CVSS, o EPSS, o KEV e a alcançabilidade que a evidência trouxe. A única skill de execução é `cve-cvss-exposure-map`.

## Quando usar

A pergunta é prioridade de exposição de um ou mais CVEs. Varredura de repositório, AWS, OWASP ou nota de teste fica nos outros playbooks. Este aqui não abre essas faixas.

## Entradas

Para cada CVE, um JSON com:

- `cve`
- `cvss_version`
- `cvss_base`
- `cvss_vector`
- `epss`
- `kev`
- `reachability`
- `public_exposure`
- `fix_available`

Mais a citação da fonte de cada número (advisory, catálogo KEV, data do EPSS). Campo não verificado entra como `null`. `kev: false` só se o catálogo foi consultado e o id não estava lá.

`authorization_id` e o ativo no `scope`. Lockfile sozinho não preenche `reachability` com `reachable`; fica `unknown`.

## Skill

`00_skills/(security)/cve-cvss-exposure-map/SKILL.md`. Leia `references/procedure.md` antes do primeiro registro. Espelho ECC: `E:\Github\ECC\skills\cve-cvss-exposure-map\`.

O script implementa `local-triage-v1`. Ele confere o vetor informado. Ele não calcula CVSS a partir do vetor, não busca código de exploit e não inventa EPSS nem KEV.

Fora deste playbook, mesmo que a skill mencione a passagem: `cve-advisory-sync` (atualizar dataset) e `cve-remediation` (aplicar versão já conhecida). `secReview_v1` analisa. Não sincroniza e não corrige.

## Passos

### C0 — Autorização e lista

- Depende de: nada.
- Faz: confirme o ativo e escreva a lista de CVEs. Um id por registro. Id que não casa `CVE-YYYY-NNNN` (quatro dígitos ou mais no final) não entra no script.
- Bloqueio: pedido de exploit, PoC ou quebra criptográfica. Status `blocked`, sem registro.

### C1 — Um CVE por execução

- Depende de: C0.
- Comando, no diretório da skill: `python scripts/score_exposure.py record.json` ou `node scripts/score-exposure.js record.json`. Um binário por CVE. Registre qual.
- Saída: o JSON do script, ao lado do registro de entrada, em `<alvo>/.security-scans/<authorization_id>/secReview/`.
- Leitura do exit: 0 é `ok` ou `incomplete`. 2 é `rejected` ou arquivo ilegível. Exit 0 não significa exposição baixa.
- `rejected` ou `incomplete`: pare esse CVE, nomeie o campo ruim e mantenha o registro anterior. Não preencha de memória.
- Prioridade nula quando o status não é `ok`.

### C2 — Leitura da banda

- Depende de: C1 com `status` `ok`.
- Faz: reporte `priority`, `confidence`, `reasons`, `uncertainties`, `flags` e o bloco `thresholds` impresso pelo script. A nota desse bloco faz parte do resultado: banda local, não FIRST, não BOD e não SSVC.
- KEV verdadeiro com exposição que não é ao mesmo tempo `not_reachable` e `no` permanece no topo da fila local (`P0`). KEV verdadeiro em ativo não alcançável e não público fica `P1` e não sai da fila. EPSS ausente fica em `uncertainties`, não vira zero.
- `confidence` `high` só quando o próprio script disse `high`.
- Gate: cada frase de prioridade aponta para o JSON do script. Número que não está nesse JSON não entra no relatório.

### C3 — Tabela

- Depende de: todos os CVEs da lista passaram por C1.
- Faz: uma linha por CVE com `cve`, `status`, `priority`, `confidence`, `flags`, `uncertainties` e caminho do JSON.
- Ordem: `P0`, `P1`, `P2`, `P3`, `P4`, depois `incomplete` e `rejected`.
- `claim`: `cve-triage-listed`. Sem certificação e sem prazo inventado.

## Parada

Pare o CVE cujo registro o script recusou. Os outros CVEs da lista continuam.

Pare o playbook se a autorização não cobre o ativo, ou se o pedido é exploit, PoC ou quebra criptográfica.

Concluído quando cada id da lista tem JSON de script e uma linha na tabela. Lista vazia conclui com `gaps: nenhum-cve-na-entrada` e zero linhas inventadas.

## Evidência

Registro de entrada, JSON do script, binário usado, exit code e a tabela. Fonte do CVSS, do EPSS e do KEV citada por campo. Próximo passo possível, fora deste playbook: quem tiver versão corrigida evidenciada pode abrir `secFix_v1` só para esse defeito, depois de um `totalSecurity_v1` que inclua o registro. Este playbook não dispara essa correção.
