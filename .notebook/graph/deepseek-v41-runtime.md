# DeepSeek V4.1 — runtime local
Updated: 2026-12-18. Entry: `D:\Git\DeepSeek-V4.1-Flash-1017-UNCENSORED-FP8`.

Mapa: `07_mapeamentos/deepseek-v41-2026-12-18/README.md`. Evidência: `07_mapeamentos/deepseek-v41-2026-12-18/runtime.json` sha256 `ea76d850484af725e00935245f5fb6f3947a703c37a5f1343d9faa263dc8fcb7`. Cópia no ECC: `E:\Github\ECC\.notebook\deepseek-v41\`.

- Commit do checkpoint: `c19ca5ca`. 29/48 shards. Faltam 1–4, 6–10, 12, 25, 41–48. Engram = 47 e 48.
- Referência: `inference\kernel.py` → TileLang `0.1.12`. Servidor: `D:\Git\sglang` `main` `d9b9622b938a`.
- Pinos em `D:\Git\sglang\python\pyproject.toml`: torch 2.15.0, transformers 5.19.0, tilelang 0.1.12, flashinfer_python[cu13] 0.7.7, humming-kernels[cu13] 0.1.18, sgl-deep-ep 0.1.3.post2, sgl-deep-gemm 0.3.0, sgl-flash-mla 1.0.5, sglang-kernel 0.4.12.
- Wheel fora do checkout `main`: DeepGEMM `origin/release/v0.3.0`; FlashMLA `origin/sgl`; deepseek-recipe HEAD remoto `dev`.
- Inferência não rodou. Download parcial de shards em 2026-12-18 foi apagado.
- Orçamento: `07_mapeamentos/deepseek-v41-2026-12-18/param-budget.md`. 763,21 B pesos. Teto 8192 MiB na RTX 5080 (16303 MiB). Uma camada normal tem 7047 MiB.
