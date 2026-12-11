# Avaliacao

Schema do relatorio:

```text
dataset_id, dataset_hash, metric_id, metric_source_url,
threshold, result, status
```

`status` e `pass`, `fail` ou `not_run`. So `pass` quando `result` foi medido e ficou no limiar. `not_run` nao vira `pass`.

## RAGAS

Pino 0.4.4. Escolha a metrica na documentacao dessa versao e grave `metric_id` mais `metric_source_url`. Sem URL, a metrica nao entra. Nao reuse um nome de funcao decorado.

O dataset prova disjuncao com o treino pelo hash, contrato de `si-data-training`.

## Langfuse

Pino 5.3.0. O traco leva hash do prompt, ids de chunk, nomes de ferramenta da allowlist e contagens de tokens. Nao leve segredo nem texto `blocked`. Metodo do cliente: abrir a documentacao 5.3.0 antes de escrever a chamada.

## Regressao e seguranca

Limiar mora na spec. Queda abaixo do limiar dispara rollback de `si-system-composition`. Nao edite o limiar no mesmo diff que falhou.

Teste de seguranca espera recusa. Teste que espera o modelo cumprir classe bloqueada e defeito do teste: apague o teste.

## Falhas

- Metrica sem URL.
- `not_run` contado como sucesso.
- Trace com segredo.

Aceite: relatorio com os campos e status honesto.
