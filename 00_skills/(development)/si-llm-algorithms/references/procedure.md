# Nucleo de referencia

Codigo: `scripts/kernels.py`. Teste: `scripts/test_kernels.py`.

## Atencao

`scaled_dot_product` calcula softmax de QK^T / sqrt(d_k) sobre V. `causal=True` impede o token de ver posicoes futuras. Linha mascarada por inteiro levanta `ValueError`.

Isto nao implementa multi-head, MLA nem DSA. Esses nomes ficam na spec e em [architectures](architectures.md), com fonte.

## RoPE

`rotate2` e a rotacao do par de coordenadas. O teste exige que a norma 3-4-5 se conserve. Nao e uma implementacao completa de frequencias de um modelo.

## BPE

`most_frequent_pair` conta pares adjacentes. Empate escolhe o par menor em ordem lexicografica. `merge_pair` funde sem sobrepor. Um token so devolve `None`. O pacote `tokenizers` da Hugging Face nao foi pinado. Nao chame a API dele daqui.

## Passo de treino, sem executar

Um passo de modelo causal e: forward, perda de proximo token, backward, atualizacao. Esta skill para no forward de referencia. `executed` de treino fica false e mora em `si-data-training`.

## Rust

`candle-core` 0.11.1 e o crate pinado. Nenhum simbolo desse crate foi copiado da docs.rs nesta sessao. Nao escreva chamada Candle de memoria. `scripts/pair_merge.rs` repete o passo de BPE em Rust std. O `rustc` desta maquina em 2026-12-11 e 1.99.1 (2026-10-13). O estavel publicado continua 1.100.1. O teste foi compilado com o binario local, nao com 1.100.1.

## Falhas

- Dizer que o nucleo stdlib e um modelo de fronteira.
- Afirmar que SSM substituiu o Transformer.
- Descrever blocos do DeepSeek-V4.1.

Aceite: unittest verde e cada bloco da spec com status.
