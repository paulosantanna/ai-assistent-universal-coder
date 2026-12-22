"""Inventory Universal and ECC skills against the local DeepSeek V4.1 runtime.

Lexical match on skill name and description. Does not execute each skill.
"""

from __future__ import annotations

import csv
import json
import re
import subprocess
from pathlib import Path

UNI = Path(r"E:\Github\ai-assistent-universal-coder")
ECC = Path(r"E:\Github\ECC")
ROOTS = {
    "universal": [
        UNI / "00_skills",
        UNI / ".agents" / "skills",
        UNI / ".codex" / "skills",
        UNI / "skills",
    ],
    "ecc": [
        ECC / "skills",
        ECC / ".agents" / "skills",
        ECC / ".cursor" / "skills",
    ],
}
NAME_RE = re.compile(r"(?m)^name:\s*['\"]?([^'\"\n#]+)")
DESC_RE = re.compile(r"(?m)^description:\s*(.*)")
STACK_RE = re.compile(
    r"deepseek|sglang|tilelang|flashinfer|vllm|llm|moe|quant|fp8|fp4|gemm|"
    r"cuda|inference|serving|huggingface|tokenizer|lora|qlora|finetune|"
    r"fine-tun|transformer|pytorch|triton|speculative|safetensor|checkpoint|"
    r"rag|kernel|engram",
    re.I,
)
RECORD_NAMES = {
    "notebook-intelligence",
    "architecture-mapper",
    "documentation-mapper",
    "documentation-11-layer-mapper",
    "domain-analysis",
    "docs-writer",
    "codenavi",
    "memory-curator",
    "handoff-manager",
    "progress-tracker",
    "learning-curator",
    "enterprise-repo-intelligence",
    "fleet-mapping",
    "documentation",
    "unified-memory",
    "domain-identification-grouping",
    "architecture-knowledge-management",
    "architecture-decision-record",
}


def frontmatter(text: str) -> tuple[str, str]:
    if not text.startswith("---"):
        return "", ""
    parts = text.split("---", 2)
    if len(parts) < 3:
        return "", ""
    fm = parts[1]
    name_match = NAME_RE.search(fm)
    name = name_match.group(1).strip() if name_match else ""
    desc = ""
    desc_match = DESC_RE.search(fm)
    if desc_match:
        rest = desc_match.group(1).strip()
        if rest in {">", "|", ">-", "|-", ""}:
            lines: list[str] = []
            for line in fm[desc_match.end() :].splitlines():
                if line and not line.startswith((" ", "\t")):
                    break
                lines.append(line.strip())
            desc = " ".join(line for line in lines if line)
        else:
            desc = rest.strip("\"'")
    return name, re.sub(r"\s+", " ", desc)[:240]


def git(repo: Path, *args: str) -> str:
    return subprocess.check_output(["git", "-C", str(repo), *args], text=True).strip()


def collect() -> list[dict]:
    rows: list[dict] = []
    for repo, paths in ROOTS.items():
        base = UNI if repo == "universal" else ECC
        by_name: dict[str, dict] = {}
        for root in paths:
            if not root.exists():
                continue
            for skill in root.rglob("SKILL.md"):
                text = skill.read_text(encoding="utf-8", errors="replace")
                name, desc = frontmatter(text)
                if not name:
                    name = skill.parent.name
                item = by_name.setdefault(
                    name,
                    {"repo": repo, "name": name, "desc": desc, "paths": []},
                )
                if desc and not item["desc"]:
                    item["desc"] = desc
                item["paths"].append(str(skill.relative_to(base)).replace("\\", "/"))
        for item in by_name.values():
            name_hit = STACK_RE.search(item["name"])
            desc_hit = STACK_RE.search(item["desc"])
            if item["name"] in RECORD_NAMES:
                relation, term = "record", "record-skill"
            elif name_hit:
                relation, term = "stack-name", name_hit.group(0).lower()
            elif desc_hit:
                relation, term = "stack-text", desc_hit.group(0).lower()
            else:
                relation, term = "other", ""
            item["relation"] = relation
            item["term"] = term
            rows.append(item)
    return rows


def runtime() -> dict:
    repos = []
    for name in (
        "sglang",
        "flashinfer",
        "DeepGEMM",
        "FlashMLA",
        "tilelang",
        "humming",
        "TileKernels",
        "deepseek-recipe",
        "DeepEP",
        "quack",
    ):
        path = Path(r"D:\Git") / name
        repos.append(
            {
                "dir": str(path),
                "branch": git(path, "rev-parse", "--abbrev-ref", "HEAD"),
                "commit": git(path, "rev-parse", "HEAD"),
                "origin": git(path, "remote", "get-url", "origin"),
            }
        )
    model = Path(r"D:\Git\DeepSeek-V4.1-Flash-1017-UNCENSORED-FP8")
    have = sorted(int(path.name.split("-")[1]) for path in model.glob("model-*-of-00048.safetensors"))
    return {
        "updated": "2026-12-18",
        "model_dir": str(model),
        "model_commit": git(model, "rev-parse", "HEAD"),
        "shards_present": have,
        "shards_missing": [n for n in range(1, 49) if n not in have],
        "shard_count_present": len(have),
        "runtime_repos": repos,
        "sglang_pins": {
            "torch": "2.15.0",
            "transformers": "5.19.0",
            "tilelang": "0.1.12",
            "flashinfer_python[cu13]": "0.7.7",
            "humming-kernels[cu13]": "0.1.18",
            "sgl-deep-ep": "0.1.3.post2",
            "sgl-deep-gemm": "0.3.0",
            "sgl-flash-mla": "1.0.5",
            "sglang-kernel": "0.4.12",
        },
        "pin_source": r"D:\Git\sglang\python\pyproject.toml",
        "branch_notes": {
            "DeepGEMM": "checkout main; origin/release/v0.3.0 matches sgl-deep-gemm==0.3.0; origin/dev is the SGLang integration branch",
            "FlashMLA": "checkout main; origin/sgl builds sgl-flash-mla; default HEAD is sgl",
            "deepseek-recipe": "checkout main; default HEAD is dev",
            "quack": "distribution name in pyproject.toml is quack-kernels",
            "humming": "distribution name in pyproject.toml is humming-kernels",
        },
    }


def main() -> None:
    rows = collect()
    payload = runtime()
    summary = {}
    for repo in ("universal", "ecc"):
        subset = [row for row in rows if row["repo"] == repo]
        summary[repo] = {
            "unique_skills": len(subset),
            "stack_name": sum(row["relation"] == "stack-name" for row in subset),
            "stack_text": sum(row["relation"] == "stack-text" for row in subset),
            "record": sum(row["relation"] == "record" for row in subset),
            "other": sum(row["relation"] == "other" for row in subset),
        }
    payload["skill_summary"] = summary
    destinations = [
        UNI / "07_mapeamentos" / "deepseek-v41-2026-12-18",
        ECC / ".notebook" / "deepseek-v41",
    ]
    for dest in destinations:
        dest.mkdir(parents=True, exist_ok=True)
        (dest / "runtime.json").write_text(json.dumps(payload, indent=2), encoding="utf-8")
        with (dest / "skills.csv").open("w", newline="", encoding="utf-8") as handle:
            writer = csv.writer(handle)
            writer.writerow(["repo", "name", "relation", "matched_term", "paths", "description"])
            for row in sorted(rows, key=lambda item: (item["repo"], item["relation"], item["name"])):
                writer.writerow(
                    [
                        row["repo"],
                        row["name"],
                        row["relation"],
                        row["term"],
                        ";".join(row["paths"]),
                        row["desc"],
                    ]
                )
    print(json.dumps(summary, indent=2))
    print("---STACK-NAME---")
    for row in sorted(rows, key=lambda item: (item["repo"], item["name"])):
        if row["relation"] == "stack-name":
            print(f"{row['repo']}\t{row['name']}\t{row['term']}")


if __name__ == "__main__":
    main()
