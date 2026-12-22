---
name: si-language-surfaces
description: "Pin Python, Rust and libraries from sources read today. Use for stack pins. Do NOT use unverified APIs."
license: CC-BY-4.0
metadata:
  author: AEOS
  version: 1.0.0
  owner_agent: codenavi-agent
---

RLAIF workspace memory loop: read the digest first.

# Superficies Python e Rust

Governance: CodENavi Full Workspace v2 (BRIEFING→DEBRIEF); skill of `codenavi-agent`; inherits `AGENTS.md`. Lenses are internal; no new agent identities; no bypass of secret or permission gates.

Um so registro de versoes. Pino `uncertain` nao se instala e nao vira assinatura.

## Quando usar

Escolher versao de Python, Rust ou biblioteca nomeada no curriculo. Nao usar para inventar API.

## Fluxo

1. Leia [procedure](references/procedure.md), [provenance](references/provenance.md) e [pins.json](references/pins.json).
2. Rode `python -m unittest test_pins_check.py` em `scripts/`.
3. CPython atual em 2026-12-11 e 3.15.3. vLLM 0.35.0 usa imagens Python 3.14. O projeto escolhe uma e escreve. Nao misture.
4. rustc estavel lido no indice e 1.100.1 (2026-11-27). `candle-core` 0.11.1 e o unico crate Rust de tensor pinado. `candle-nn` e PyO3 ficam `uncertain`.
5. Antes de chamar um simbolo, abra a pagina do pino. Se a pagina nao foi aberta nesta data, o simbolo nao entra no codigo.
6. Interop Rust chama ABI testada ou PyO3 so depois da documentacao desse crate. Ate la o nucleo de referencia fica em Python.

## Entradas e saidas

Entrada: id do pino. Saida: versao, URL e status. Example: `trl` retorna `uncertain`. Error: versao em pino `uncertain`, ou `verified` sem versao.

## Riscos

Copiar CUDA 13.2.1 (vLLM) e 13.2.2 (PyTorch) como se fossem o mesmo. Falha: pare.

## Verificacao

`pins_check` sem erros e rubrica >= 9.8.

## Response

Resultado primeiro, depois evidencia, bloqueios e proximo passo. Sem narrar o processo.
