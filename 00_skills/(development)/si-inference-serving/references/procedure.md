# Serving

## Pinos que nao se misturam

- vLLM 0.35.0, release de 2026-12-08: imagens em Python 3.14, CUDA 13.2.1.
- PyTorch 2.15: toolkit CUDA 13.2.2 no blog, e rodas 13.4 citadas no mesmo texto.
- CPython 3.15.3 e o interpretador atual. Suporte do vLLM a 3.15 esta `uncertain`.

O projeto grava qual par vai usar. Nao instale a partir desta pagina sem reler o release.

## Cache

Cache KV: reutiliza K e V dos tokens ja vistos. Politica na spec: `dtype`, `max_tokens`, e o que acontece quando enche (rejeitar ou truncar, um dos dois).

Cache semantico: chave por similaridade de embedding, com limiar numerico. Regra: se `boundary.classify` do prompt novo e `blocked`, nao sirva o hit. Teste essa regra antes de ligar o cache.

## Quantizacao e kernel

Formatos nomeados no release 0.35.0 incluem FP8, MXFP4 e NVFP4 como dtypes de serving daquele texto. Nao sao um catalogo completo. Formato fora dessa lista precisa de URL.

Kernel proprio: compare com `kernels.scaled_dot_product` na mesma entrada e no mesmo seed. Tolerancia na spec. Sem paridade, o kernel nao sobe. Esta pasta nao contem fonte CUDA.

## MoE no servidor

`experts_total` e `experts_active` vem do model card. Sem card, `uncertain`, e o servidor nao afirma capacidade.

## Borda HTTP

FastAPI 0.167.0 e Pydantic 2.14.4. Abra a documentacao dessa versao antes de nomear a classe de streaming. Dois saltos (geracao e HTTP) cancelam juntos. Health check sem o modelo carregado nao diz `ready`.

## Falhas

- CUDA unificado num numero so.
- Cache semantico devolvendo resposta de prompt bloqueado.
- Assinatura FastAPI escrita de memoria.

Aceite: spec com os pinos separados, politica de KV, formato ou `none`, e health check.
