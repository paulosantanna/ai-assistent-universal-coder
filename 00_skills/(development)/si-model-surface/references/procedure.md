# Chamada de provedor

Schema do registro:

```text
provider, model_id, context_limit, context_limit_url, temperature,
task, output_schema, prompt_hash, input_tokens, output_tokens,
latency_ms, boundary_status
```

`context_limit` e inteiro so com `context_limit_url`. Sem URL, os dois campos ficam `uncertain`.

## Passos

1. `boundary.classify` no texto do usuario. `blocked` ou `rejected` nao chama o provedor.
2. Produtos ChatGPT, Claude e Gemini nao sao a API. A chamada usa o endpoint documentado do provedor na data do registro. Nao raspe a UI.
3. Engenharia de prompt: contrato do sistema, tarefa, evidencias citadas, schema de saida, e a frase de recusa das classes de `si-ai-security`. Nao inclua pedido para ignorar a politica.
4. Temperatura 0 quando a tarefa e extracao ou ferramenta. Valor maior exige o motivo na spec.
5. Timeout, codigo 429 e chave de idempotencia seguem a pagina do provedor. Se a pagina nao descreve retentativa, nao invente backoff.
6. Streaming desta chamada, quando existir, obedece `si-inference-serving`.
7. O log guarda `prompt_hash`, nao o segredo e nao o corpo bloqueado.

## Falhas

- Limite de contexto chutado.
- Temperatura ausente.
- Segredo no repositorio ou no registro.
- Pedido `blocked` enviado mesmo assim.

Aceite: os campos do schema preenchidos, ou `uncertain` explicito no limite.
