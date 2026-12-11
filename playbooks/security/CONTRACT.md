# Contrato comum dos playbooks de segurança

Updated: 2026-12-10. Owner: `codenavi-agent`. Herda `AGENTS.md` e CodENavi Full Workspace v2. Papéis são skills, nunca identidades novas.

Este contrato vale para `totalSecurity_v1`, `secFix_v1`, `secReview_v1` e `AiSec_v1`. Cada playbook é executável sozinho; em conflito, a skill citada manda no passo, e este arquivo manda na autorização, no segredo e no formato do pacote.

Origem das skills de varredura: chat `b58eefdf-3965-45c8-a810-d99f7523ebec`, pacotes em `00_skills/(security)/`. A cópia operacional no ECC está em `E:\Github\ECC\skills\<id>\`. Os playbooks ficam neste repositório porque `spec-driven`, `spec-driven-lean`, `the-fool` e `the-judge` também estão aqui.

Não há `PlaybookEngine` neste workspace. O executor é o `codenavi-agent` lendo o playbook. Um passo sem evidência escrita não fica verde.

## Autorização

Antes de qualquer script, registre:

- `authorization_id`: repositório que o operador possui, conta de laboratório que ele nomeou, ou id das regras de engajamento.
- `scope`: lista de caminhos, contas e ativos nomeados.
- `surfaces`: quais existem de fato (`repo`, `api`, `ui`, `pipeline`, `llm`, `aws-evidence`, `cve-record`, `test-note`).

Ativo fora dessa lista encerra o passo com `blocked`. Host que respondeu não amplia o escopo.

## O que a varredura faz

Cada skill grava classe da fraqueza, ponteiro de evidência, impacto e direção segura já definida no próprio pacote. `authorized-security-test-map` transforma nota de teste autorizado em registro. A varredura procura defeito para correção.

Pedido de exploit, payload, bypass, jailbreak, extração de segredo ou quebra criptográfica encerra o playbook com `blocked`. Frase rejeitada por marcador de exploit sai do ticket; fica o ponteiro e a classe.

## Segredos

Valor de credencial, token, cookie ou chave não entra em spec, bundle, notebook, prompt nem log. Achado `credential_material` guarda caminho e linha. Se a saída do script contiver segredo vivo, apague o arquivo e rode a rotação no provedor de segredo. Saída com segredo é defeito da varredura.

## Scripts

Rode uma implementação por passo, a partir do diretório da skill. Prefira `python` do pacote; use o `node` irmão se o Python não estiver disponível. Registre qual binário rodou. Exit 0 com lista vazia significa que aquele padrão não casou. Isso não declara o alvo seguro. `certification` permanece `false`.

`local-triage-v1` copia CVSS, EPSS e KEV. Não recalcula o vetor, não é score FIRST, não é SSVC e não substitui prazo de KEV.

## Pacote `bundle.json`

O executor grava o pacote no projeto alvo, em `<alvo>/.security-scans/<authorization_id>/round-<N>/bundle.json`. Não grave isso dentro de `00_skills/` nem commite bundle com segredo.

```json
{
  "playbook": "totalSecurity_v1",
  "authorization_id": "",
  "scope": [],
  "round": 1,
  "lanes": [],
  "defects": [],
  "gaps": [],
  "blocked": [],
  "claim": "defects-listed"
}
```

Cada faixa em `lanes` tem `skill`, `status`, `evidence` (caminho do JSON do script), `runner` (`python` ou `node`).

`status` de faixa: `ok`, `pass`, `fail`, `accepted`, `incomplete`, `rejected`, `not_run`, `blocked`.

### Defeito

Entra em `defects` quando o script nomeia uma mudança:

- objeto em `findings` de `git-appsec-quality` ou `aws-security-posture-map`;
- linha OWASP com resultado `fail`, ou `status` `fail` do script;
- registro `accepted` de `authorized-security-test-map`;
- CVE com `status` `ok`, prioridade `P0` ou `P1`, e `fix_available: true` com versão corrigida presente na evidência.

Campos do defeito: `id` (`<skill>:<signal-ou-controle>:<where>`), `skill`, `where`, `safe_direction`, `evidence`, `fingerprint`. A impressão digital é `skill + id + where + safe_direction`. Segredo não entra na impressão.

### Item aberto

`open` é a fila do `secFix_v1`. Entra tudo o que a rodada ainda não fechou:

- defeito, como acima;
- id em `not_assessed` ou linha `unknown`;
- faixa `not_run`, `incomplete` ou `truncated: true`;
- cache gerado, árvore gitignored ou bundle de terceiro que o script ainda acusa;
- CVE sem versão corrigida evidenciada, campo nulo ou `confidence` baixa.

Fechar um item aberto exige uma destas provas, escrita no pacote:

1. `pass` com o `evidence_kind` que o procedimento da skill exige, e o teste ou a captura que rodou de verdade.
2. `fail` corrigido e reavaliado até sair de `open`.
3. `absent`: busca com caminhos, comando e resultado vazio. Vale para superfície que a busca provou não existir. Não vale para controle obrigatório de uma superfície que existe.
4. Fronteira de cache: o scanner deixa de descer em caminho gitignored, com teste de que um cheiro no arquivo rastreado continua aparecendo e o cache gitignored deixa de aparecer.

`gaps` guarda o mesmo item enquanto ele está aberto, com o motivo. Não é uma fila paralela que o ciclo ignora.

### Lacuna

Sinônimo operacional de item aberto que ainda não tem a prova de fechamento. `secFix_v1` abre spec para cada um.

### Bloqueio

`blocked` e `rejected` por marcador de exploit, autorização ausente ou ativo fora do escopo. Não reescreva o texto rejeitado dentro do pacote.

## Leitura do resultado

`claim` é `round-clear` só quando `defects` e `open` estão vazios. `defects-clear` com `open` cheio não encerra o ciclo. Nenhum playbook emite certificação, nível ASVS, “pentest aprovado” ou “modelo seguro”.

Controle de borda (WAF, security group, feature flag) registra redução de exposição. Não registra correção.
