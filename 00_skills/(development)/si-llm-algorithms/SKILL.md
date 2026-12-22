---
name: si-llm-algorithms
description: "Specify Transformer math and verified 2026 variants. Use for from-scratch LLM algorithms. Do NOT use to launch training."
license: CC-BY-4.0
metadata:
  author: AEOS
  version: 1.0.0
  owner_agent: codenavi-agent
---

RLAIF workspace memory loop: read the digest first.

# Algoritmos de LLM

Governance: CodENavi Full Workspace v2 (BRIEFING→DEBRIEF); skill of `codenavi-agent`; inherits `AGENTS.md`. Lenses are internal; no new agent identities; no bypass of secret or permission gates.

Nucleo numerico de referencia. Nao e um treino e nao baixa pesos.

## Quando usar

Atencao, BPE, bloco Transformer, MoE ou o que especializou o Transformer ate 2026-12-11. Nao usar para servir ou para jailbreak.

## Fluxo

1. Leia [procedure](references/procedure.md), [architectures](references/architectures.md) e [provenance](references/provenance.md).
2. Rode `python -m unittest test_kernels.py` em `scripts/`. O teste que falha corrige o nucleo, nao a assercao.
3. Atencao de referencia: softmax(QK^T / sqrt(d)) V, com mascara causal opcional. RoPE aqui e a rotacao 2D que preserva norma.
4. Um passo de BPE conta o par adjacente mais frequente, com desempate estavel, e funde esse par.
5. MoE so entra na spec com contagem de especialistas e quantos ativam por token, copiados do model card. Sem card, fica `uncertain`.
6. Variante sem fonte primaria nesta data fica `uncertain`. Nao diga que o Transformer foi substituido.

## Entradas e saidas

Entrada: shapes, mascara, corpus de brinquedo ou model card. Saida: tensores de referencia ou `uncertain`. Example: mascara causal zera o futuro. Error: softmax de linha inteira `-inf` levanta `ValueError`.

## Riscos

Tratar o nucleo stdlib como modelo de fronteira. Falha: pare se a forma nao fecha.

## Verificacao

`test_kernels.py` verde e rubrica >= 9.8. Abaixo de 9.8 replaneja.

## Response

Resultado primeiro, depois evidencia, bloqueios e proximo passo. Sem narrar o processo.
