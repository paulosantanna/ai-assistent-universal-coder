---
name: si-inference-serving
description: "Specify vLLM, KV cache, quantization and streams. Use for inference serving. Do NOT use to attack a host."
license: CC-BY-4.0
metadata:
  author: AEOS
  version: 1.0.0
  owner_agent: codenavi-agent
---

RLAIF workspace memory loop: read the digest first.

# Inferencia e serving

Governance: CodENavi Full Workspace v2 (BRIEFING→DEBRIEF); skill of `codenavi-agent`; inherits `AGENTS.md`. Lenses are internal; no new agent identities; no bypass of secret or permission gates.

Plano de servir. Nao instala vLLM e nao escreve kernel CUDA de ataque.

## Quando usar

vLLM, quantizacao, cache KV, cache semantico, FastAPI, streaming ou kernel proprio. Nao usar para treinar.

## Fluxo

1. Leia [procedure](references/procedure.md) e [provenance](references/provenance.md).
2. vLLM 0.35.0: as imagens do release usam Python 3.14 e CUDA 13.2.1. PyTorch 2.15 cita toolkit 13.2.2. Nao junte os dois numeros.
3. Cache KV guarda K e V passados. Cache semantico e outro armazenamento: limiar de similaridade na spec, e um prompt inseguro nao pode herdar resposta de um prompt seguro.
4. Quantizacao nomeia o formato lido no release ou no model card. Formato ausente fica `none` ou `uncertain`.
5. Kernel proprio so passa se igualar `kernels.py` of skill `si-llm-algorithms` dentro da tolerancia declarada, no mesmo seed. Esta skill nao entrega fonte CUDA.
6. FastAPI 0.167.0 e a borda HTTP. A assinatura de streaming nao foi copiada da documentacao; abra a pagina 0.167 antes de escrever a chamada. Dois saltos, modelo e HTTP, precisam de cancelamento.

## Entradas e saidas

Entrada: id do modelo, contexto, lote, politica de KV, formato. Saida: spec de serving. Example: sem pagina de streaming, a rota fica `uncertain`. Error: colapsar CUDA 13.2.1 com 13.2.2 reprova o pino.

## Riscos

OOM, cache semantico servindo conteudo bloqueado, segredo no log. Falha: pare.

## Verificacao

Spec com health check, pinos separados e rubrica >= 9.8.

## Response

Resultado primeiro, depois evidencia, bloqueios e proximo passo. Sem narrar o processo.
