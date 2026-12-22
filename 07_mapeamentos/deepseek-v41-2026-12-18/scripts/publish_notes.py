"""Insert the 2026-12-18 DeepSeek map into the notebook and AEOS evidence."""

from pathlib import Path

ROOT = Path(r"E:\Github\ai-assistent-universal-coder")
NB = ROOT / ".notebook"

index = NB / "INDEX.md"
text = index.read_text(encoding="utf-8")
needle = "- [LEARNING](LEARNING.md)"
pos = text.find(needle)
if pos < 0:
    raise SystemExit("index needle missing")
line_end = text.find("\n", pos)
insert = (
    "- [deepseek-v41-runtime](graph/deepseek-v41-runtime.md) — runtime local no main, "
    "pinos do SGLang e 29/48 shards | graph | deepseek, sglang, runtime\n"
    "- [deepseek-v41-skills](graph/deepseek-v41-skills.md) — 405 skills Universal e 437 ECC "
    "classificadas para esse runtime | graph | deepseek, skills, mapping\n"
)
if "deepseek-v41-runtime" not in text:
    text = text[: line_end + 1] + insert + text[line_end + 1 :]
text = text.replace("Last updated: 2026-11-09", "Last updated: 2026-12-18", 1)
index.write_text(text, encoding="utf-8")

flash = NB / "graph" / "deepseek-v41-flash.md"
flash_text = flash.read_text(encoding="utf-8")
old = (
    "Updated: 2026-11-03. Entry point: "
    "`D:/Git/DeepSeek-V4.1-Flash-1017-UNCENSORED-FP8/trainer/README.md`."
)
new = (
    "Updated: 2026-12-18. Runtime: `.notebook/graph/deepseek-v41-runtime.md`. "
    "Trainer abaixo, entry `D:/Git/DeepSeek-V4.1-Flash-1017-UNCENSORED-FP8/trainer/README.md`."
)
if old not in flash_text:
    raise SystemExit("flash needle missing")
flash.write_text(flash_text.replace(old, new, 1), encoding="utf-8")

blocks = {
    "MEMORY.md": """## DeepSeek V4.1 - runtime local no main - 2026-12-18

Updated: 2026-12-18. Entry point: `07_mapeamentos/deepseek-v41-2026-12-18/README.md`.

- Fact: checkpoint `c19ca5ca4eaeb79d29fdf08aea8327da95b1116a` tem 29 de 48 shards. Faltam 1-4, 6-10, 12, 25, 41-48. Engram sao 47 e 48.
- Fact: servidor clonado em `D:/Git/sglang` main `d9b9622b938a`. Pinos em `python/pyproject.toml`: torch 2.15.0, transformers 5.19.0, tilelang 0.1.12, flashinfer_python[cu13] 0.7.7, humming-kernels[cu13] 0.1.18, sgl-deep-ep 0.1.3.post2, sgl-deep-gemm 0.3.0, sgl-flash-mla 1.0.5, sglang-kernel 0.4.12.
- Fact: o wheel nao esta no checkout main de DeepGEMM (`origin/release/v0.3.0`), FlashMLA (`origin/sgl`) e deepseek-recipe (HEAD remoto `dev`).
- Decision: matriz de 405 skills Universal e 437 ECC fica em `skills.csv`. A coluna relation e lexica. Inferencia nao foi executada.
- Evidence: `07_mapeamentos/deepseek-v41-2026-12-18/runtime.json` sha256 `ea76d850484af725e00935245f5fb6f3947a703c37a5f1343d9faa263dc8fcb7`. Copia em `E:/Github/ECC/.notebook/deepseek-v41/`.

""",
    "HANDOFF.md": """## DeepSeek V4.1 - mapa do runtime - 2026-12-18

Updated: 2026-12-18. Entry point: `07_mapeamentos/deepseek-v41-2026-12-18/README.md`.

- Runtime local gravado nos dois repos. Clones em `D:/Git` no main. Checkpoint continua com 29/48 shards.
- Proximo, se Paulo pedir: completar shards ou compilar o SGLang. Nao baixar pesos sem espaco em disco.
- Evidencia: `runtime.json` sha256 `ea76d850484af725e00935245f5fb6f3947a703c37a5f1343d9faa263dc8fcb7`.

""",
    "PROGRESS.md": """# DeepSeek V4.1 - mapa do runtime - 2026-12-18

Updated: 2026-12-18. Entry point: `07_mapeamentos/deepseek-v41-2026-12-18/README.md`.

- [x] Inventario dos clones em `D:/Git` no main e dos pinos de `sglang/python/pyproject.toml`.
- [x] Matriz das 405 skills Universal e 437 ECC em `skills.csv`.
- [x] Copia da evidencia no ECC `.notebook/deepseek-v41/`.
- [x] Download parcial de shards interrompido e apagado.

""",
    "LEARNING.md": """## Checkout main nao e o branch do wheel - 2026-12-18

Updated: 2026-12-18. Entry point: `D:/Git/sglang/python/pyproject.toml`. Evidence: `07_mapeamentos/deepseek-v41-2026-12-18/runtime.json`.

- Trigger: clonar o main de um fork cujo pacote publicado sai de outro branch.
- Root cause: o SGLang pina `sgl-deep-gemm==0.3.0` e `sgl-flash-mla==1.0.5`, mas os checkouts pedidos no main sao `origin/release/v0.3.0` e `origin/sgl`.
- Fix/prevention: gravar o commit do checkout e o branch do wheel no mesmo mapa. Nao tratar o nome main como a versao pinada.
- Reuse scope: qualquer fork com branch de release separado do main.

""",
}
markers = {
    "MEMORY.md": "DeepSeek V4.1 - runtime local no main - 2026-12-18",
    "HANDOFF.md": "DeepSeek V4.1 - mapa do runtime - 2026-12-18",
    "PROGRESS.md": "DeepSeek V4.1 - mapa do runtime - 2026-12-18",
    "LEARNING.md": "Checkout main nao e o branch do wheel - 2026-12-18",
}
for name, block in blocks.items():
    path = NB / name
    current = path.read_text(encoding="utf-8")
    if markers[name] not in current:
        path.write_text(block + "\n" + current, encoding="utf-8")
        print("prepended", name)
    else:
        print("already", name)

src = ROOT / "07_mapeamentos" / "deepseek-v41-2026-12-18" / "runtime.json"
dst = ROOT / ".aeos" / "evidence" / "deepseek-v41-2026-12-18-runtime.json"
dst.write_bytes(src.read_bytes())
print("evidence", dst.stat().st_size)
