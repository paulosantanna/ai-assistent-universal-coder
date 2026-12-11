# Composicao

## Diagnose

Liste processos, unidades de deploy e quem grava cada dado. Chame de monolito se um processo e o dono. Chame de servicos se ha fronteira de deploy ja em producao. Nao proponha corte sem essa lista.

## Corte

So se a spec nomear `seam`, `contract_version` e `rollback`. Falta um dos tres: nao corte. Modulo que a spec nao cita nao se move.

## Encaixe

Alvo tipico: SAP, CRM, ERP ou qualquer aplicacao que ja existe. A fronteira e uma camada anticorrupcao.

Contrato: `auth`, `command`, `idempotency_key`, `timeout_ms`, `partial_failure`, `system_of_record`. O modelo nao escreve no sistema de registro. Quem escreve e o comando da aplicacao, depois da validacao.

Falha parcial devolve o estado anterior visivel ao usuario. Timeout nao repete comando sem a mesma chave de idempotencia.

## Modulo novo

Flag nasce off. Nome da flag na spec. `si-evals-observability` precisa de `pass` antes de ligar. Rollback: flag off e o id do artefato anterior. Se ninguem ensaiou, grave `rollback: not_rehearsed`. Nao diga que ensaiou.

Schema de resposta novo exige `contract_version` novo. O cliente antigo continua na versao anterior.

## Falhas

- Reescrita de modulo fora da spec.
- Modelo com credencial de escrita no ERP.
- Flag ligada sem relatorio de avaliacao.

Aceite: diagnose citada, contrato versionado, flag e rollback.
