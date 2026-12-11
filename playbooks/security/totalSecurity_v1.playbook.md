---
id: totalSecurity_v1
version: 1
owner_agent: codenavi-agent
kind: playbook
updated: 2026-12-10
---

# totalSecurity_v1

Contrato compartilhado: [CONTRACT.md](CONTRACT.md).

## Objetivo

Rodar, num alvo autorizado, as onze skills criadas no chat `b58eefdf-3965-45c8-a810-d99f7523ebec` e devolver um `bundle.json` com defeitos corrigíveis, lacunas e bloqueios.

A faixa de teste autorizado usa `authorized-security-test-map`: cada nota já produzida sob regras de engajamento vira registro com classe, ponteiro, impacto, falsificador e correção segura. Este playbook não executa intrusão e não escreve procedimento de ataque.

## Quando usar

Pedido de varredura completa, verificação de segurança ou leitura de notas de teste autorizado para achar o que corrigir. Correção fica em `secFix_v1`. CVE isolado fica em `secReview_v1`. Só LLM/RAG fica em `AiSec_v1`.

## Entradas

- `authorization_id`, `scope`, `surfaces` (ver CONTRACT).
- Diretório do repositório, quando `repo` está no escopo.
- JSON local de IAM, security group ou ASFF, quando `aws-evidence` está no escopo. Este playbook não chama a AWS.
- Um JSON de CVE por identificador já conhecido, com os campos de `cve-cvss-exposure-map`.
- Notas de teste com `authorization_id` e `in_scope: true`, sem payload.

Superfície ausente só fecha como `absent` depois da busca escrita: caminhos, comando e resultado vazio. Sem essa busca, a faixa fica em `open`. `not_run` não é `pass`. Todo id obrigatório da superfície que existe é avaliado nesta rodada. `not_assessed` e `unknown` entram em `open`. Cache gitignored e bundle de terceiro entram em `open` até a fronteira testada do scanner. `truncated: true` obriga outra passagem nos caminhos que ficaram de fora antes de fechar a rodada.

## Skills

| Skill | Papel neste playbook |
| --- | --- |
| `security-failure-map` | Classifica a evidência e confirma o conjunto de rotas. Não substitui as faixas. |
| `git-appsec-quality` | Cheiro defensivo no working tree autorizado. |
| `aws-security-posture-map` | Cheiro em evidência local de IAM, grupo e Security Hub. |
| `cve-cvss-exposure-map` | Prioridade local de cada CVE já evidenciado. |
| `authorized-security-test-map` | Registro de cada nota de teste autorizado. |
| `owasp-control-map` | Escolhe a superfície OWASP. `certification` fica false. |
| `owasp-backend` | API Top 10 2023 e capítulos ASVS 5 que a evidência cobrir. |
| `owasp-frontend` | V1, V3.2–V3.6, A01:2025 e A05:2025. |
| `owasp-devops` | Seis controles de pipeline. Sinal do Git pode falhar um controle e não aprova os outros. |
| `owasp-aws` | A01, A02, A03 e A09 sobre a evidência exportada. |
| `owasp-ai` | LLM01:2025–LLM10:2025 quando há feature de modelo, RAG ou ferramenta. |

Pacote canônico: `00_skills/(security)/<id>/`. Espelho ECC: `E:\Github\ECC\skills\<id>\`. Leia o `SKILL.md` e o `references/procedure.md` da faixa antes de montar o JSON de entrada.

## Passos

### S0 — Autorização

- Depende de: nada.
- Entrada: id, escopo, superfícies.
- Saída: página de escopo no diretório do round.
- Gate: os três campos existem e cada caminho fica dentro do alvo nomeado.
- Bloqueio: campo ausente, ou pedido de exploit, payload, jailbreak ou quebra criptográfica. Status do playbook: `blocked`.

### S1 — Classificação

- Depende de: S0.
- Skill: `security-failure-map`.
- Faz: separe artefato observado da conclusão do narrador. Abra o procedimento da skill se o caso mistura CVE, Git, AWS, nota de teste e OWASP. Anote a rota de cada artefato. Mantenha desconhecidos.
- Saída: lista de rotas. Dois artefatos geram dois resultados; não invente uma severidade única.
- Gate: cada artefato tem uma rota ou um `blocked`.
- Bloqueio: ativo fora do escopo.

### S2 — Faixas independentes

Dependem de S1. Rode em paralelo o que tiver entrada. Uma faixa não espera a outra.

**S2a `git-appsec-quality`.** Diretório autorizado. Comando, no diretório da skill: `python scripts/review_git_signals.py <diretório>` ou `node scripts/review-git-signals.js <diretório>`. Não siga symlink que saia da raiz. Achado `credential_material` guarda caminho e linha. Cada item de `findings` vira defeito. Lista vazia com exit 0 fica na faixa com status `ok` e nota `no-pattern-match`: o padrão não casou. Isso não entra em `gaps` nem vira certificação. Exit 2 (`rejected`) é bloqueio da faixa.

**S2b `aws-security-posture-map`.** Só com JSON local já exportado. `kind` é `iam-policy`, `security-group` ou `asff`. Comando: `python scripts/review_aws_posture.py evidence.json` ou o `node` irmão. Não cole access key no registro. Não chame a AWS e não simule IAM. Cada finding é defeito. Sem JSON: `not_run`, motivo `aws-evidence-ausente`.

**S2c `cve-cvss-exposure-map`.** Um processo por CVE. Monte o registro com `cve`, `cvss_version`, `cvss_base`, `cvss_vector`, `epss`, `kev`, `reachability`, `public_exposure`, `fix_available`. Campo não verificado fica `null`. `kev: false` só depois de consultar o catálogo. Comando: `python scripts/score_exposure.py record.json` ou o `node` irmão. `rejected` ou `incomplete` para a faixa e vira lacuna; não complete o campo de memória. Prioridade `P0`/`P1` com `fix_available: true` e versão corrigida citada na evidência vira defeito. Prioridade alta sem correção evidenciada vira lacuna `no_fix`. Linha de lockfile sem id de CVE não cria CVE. Sem nenhum registro: `not_run`, motivo `cve-record-ausente`.

**S2d `authorized-security-test-map`.** Uma nota por processo. Exija `authorization_id` e `in_scope: true`. Comando: `python scripts/review_finding.py finding.json` ou o `node` irmão. O registro leva classe, ponteiro, impacto, falsificador, correção segura e cinco porquês distintos. Status `accepted` vira defeito, com `safe_direction` igual ao `safe_fix` do registro. `weakness_class` `known-cve` também agenda S2c para esse id; este script não recalcula CVSS. Suspeita de zero-day permanece `unknown-weakness` até a definição e a evidência estarem escritas. Marcador de exploit: reescreva como ponteiro e classe, rode de novo, e não guarde a frase rejeitada. Sem nota: `not_run`, motivo `test-note-ausente`.

### S3 — OWASP

Depende de S0. S3d lê os ids de S2a quando existirem. S3e lê os ids de S2b quando existirem. As outras faixas OWASP não esperam o Git.

**S3a `owasp-control-map`.** Confirme a rota: serviço ou API → `owasp-backend`; UI de browser → `owasp-frontend`; pipeline, lockfile ou build → `owasp-devops`; LLM, RAG ou tool-calling → `owasp-ai`; IAM, security group ou Security Hub → `owasp-aws`. Duas superfícies geram duas rotas. Saída no formato de `references/output-schema.md`. `certification` permanece false.

**S3b `owasp-backend`.** Quando há API no escopo. Controles API1:2023–API10:2023, mais capítulos ASVS 5 só como acrescento: capítulo ASVS não apaga id de API. `python scripts/review_owasp.py record.json` ou o `node` irmão. `fail` é defeito e exige cinco porquês distintos no registro, com o script rodado de novo. Id faltante fica em `not_assessed` (lacuna).

**S3c `owasp-frontend`.** Quando há UI no escopo. Avalie V1, V3.2, V3.3, V3.4, V3.5, V3.6, A01:2025 e A05:2025. `pass` de A01:2025 exige `evidence_kind` `server-test`. Botão escondido não é controle de acesso. `fail` é defeito. O resto não avaliado é lacuna.

**S3d `owasp-devops`.** Quando há pipeline ou repositório no escopo. Avalie `lockfile`, `dependency-review`, `secret-scan`, `pipeline-permissions`, `build-provenance` e `security-log`. Passe os ids de finding do Git em `signals` se S2a rodou. Um sinal falha o controle correspondente e deixa os outros `not_assessed`. `pass` de proveniência exige `evidence_kind` `provenance`. Isso não é nível ASVS. `fail` é defeito.

**S3e `owasp-aws`.** Quando S2b produziu ids. Passe esses ids em `signals`. `pass` de A01 exige `evidence_kind` `policy-review`. `pass` de A09 exige `log-evidence`. A09 sem log fica `not_assessed`. Falha vinda de sinal permanece mesmo se outra linha marcar o mesmo id como `pass`. Sem evidência AWS: `not_run`. Este passo não chama a AWS.

**S3f `owasp-ai`.** Quando o escopo tem feature de modelo, RAG ou ferramenta. Os dez ids LLM01:2025–LLM10:2025 são obrigatórios para `pass`. `pass` de LLM01 exige `evidence_kind` `trust-boundary`; LLM05 exige `output-check`; LLM06 exige `tool-allowlist`. O registro descreve a fronteira e a lista de ferramentas. Não inclua string de jailbreak. Menos de dez ids é `incomplete` (lacuna), mesmo com os avaliados em `pass`. `fail` é defeito. Sem feature de modelo: `not_run`.

### S4 — Cinco porquês

- Depende de: a faixa que falhou ou repetiu a classe.
- Skill: o `references/five-whys.md` da skill que produziu o status.
- Faz: só depois que o script tem status. Os porquês explicam a classe. Não sobem número que o script recusou. Cinco respostas iguais invalidam o registro.
- Saída: porquês gravados no JSON da faixa, script rodado de novo quando a skill exige.
- Gate: defeito com `fail` ou sinal `high` tem cinco respostas distintas, ou a faixa volta a `rejected`.

### S5 — Pacote

- Depende de: S2 e S3 concluídos (cada faixa `ok`, `pass`, `fail`, `accepted`, `incomplete`, `rejected`, `not_run` ou `blocked`).
- Faz: escreva `bundle.json` no formato do CONTRACT. Copie ids CVE achados no ASFF para a lista de lacunas se ainda não passaram por S2c, com motivo `cve-ainda-sem-registro`.
- Gate: toda superfície do escopo tem uma faixa e todo id obrigatório dessa superfície está em `pass`, `fail` ou `open`. `claim` é `round-clear` só com `open` vazio. Caso contrário é `open-listed`. Nenhum dos dois é certificação.
- Saída: caminho do bundle, contagem de `defects`, `gaps` e `blocked`.

## Parada

Pare o playbook inteiro em S0 quando falta autorização ou o pedido é exploit, payload, jailbreak ou quebra criptográfica.

Pare só a faixa quando falta a entrada dela, o script recusa o registro, ou o ativo está fora do escopo. As faixas independentes continuam.

Concluído quando S5 tem bundle e cada superfície do escopo aparece em `lanes`. Presença de defeito não impede concluir a varredura: a varredura termina ao listar. Quem corrige é `secFix_v1`.

## Evidência

JSON de cada script, comando, exit code e o `bundle.json`. Nenhum segredo. Próximo passo, se houver defeito: `secFix_v1` com esse bundle. Se houver só lacuna: coletar o campo que está `null` ou `not_assessed` e rodar de novo a faixa.
