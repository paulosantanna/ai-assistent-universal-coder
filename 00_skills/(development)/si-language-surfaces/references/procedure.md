# Pinos

Arquivo: [pins.json](pins.json). Cheque: `scripts/pins_check.py`.

`verified` exige versao e URL https. `uncertain` exige nota e proibe versao. Data do arquivo: 2026-12-11.

## Escolha de runtime

Python de linguagem: 3.15.3, release de 2026-12-08. Python das imagens vLLM 0.35.0: 3.14. Escreva qual dos dois o projeto usa. Nao assuma que a biblioteca aceita 3.15.

Rust: 1.100.1, notas de 2026-11-27. Nao havia estavel mais novo no indice lido em 2026-12-11.

Tensor em Rust: somente `candle-core` 0.11.1. Nao copie chamada. `candle-nn` e PyO3 permanecem `uncertain`.

## Regra de simbolo

Se o pino e `verified` e a pagina lida nao mostra o simbolo, o simbolo nao entra. Se o pino e `uncertain`, nao ha simbolo.

CUDA: grave 13.2.1 quando o assunto e o build vLLM 0.35.0 e 13.2.2 quando o assunto e o toolkit default do PyTorch 2.15. Sao fontes diferentes.

## Falhas

- Instalar pino `uncertain`.
- Um numero de CUDA para os dois produtos.
- API de FastAPI, LangGraph ou RAGAS escrita sem abrir a pagina do pino.

Aceite: `pins_check` com `ok: true`.
