# Proveniencia

Checado em 2026-12-11.

Pinos: [pins.json](../../si-language-surfaces/references/pins.json).

Arquitetura: https://arxiv.org/abs/2512.02556 e https://github.com/vllm-project/vllm/releases/tag/v0.35.0.

O nucleo em `scripts/kernels.py` e o par em `scripts/pair_merge.rs` sao codigo deste repositorio, nao uma copia de paper. `rustc --test` em 2026-12-11 usou o binario local 1.99.1, dois testes ok. O estavel publicado no mesmo dia e 1.100.1.
