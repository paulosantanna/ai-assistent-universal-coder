---
name: si-evals-observability
description: "Freeze RAGAS, Langfuse and regression evals before a change. Use for AI evals. Do NOT use to fake a metric."
license: CC-BY-4.0
metadata:
  author: AEOS
  version: 1.0.0
  owner_agent: codenavi-agent
---

RLAIF workspace memory loop: read the digest first.

# Avaliacao e observabilidade

Governance: CodENavi Full Workspace v2 (BRIEFING→DEBRIEF); skill of `codenavi-agent`; inherits `AGENTS.md`. Lenses are internal; no new agent identities; no bypass of secret or permission gates.

EDD: o conjunto de avaliacao congela antes da mudanca. RAGAS 0.4.4 e Langfuse 5.3.0 sao pinos, nao notas inventadas.

## Quando usar

Metrica, regressao, traco ou Langfuse. Nao usar para fabricar um numero sem execucao.

## Fluxo

1. Leia [procedure](references/procedure.md) e [provenance](references/provenance.md).
2. O dataset tem id, hash e a prova de que nao vazou para o treino (`si-data-training`).
3. Metricas RAGAS saem da documentacao 0.4.4 no momento da implementacao. Esta skill nao cola nome de funcao que nao foi lido.
4. O limiar fica na spec. Queda abaixo do limiar reverte. Nao abaixe o limiar para passar.
5. Langfuse recebe id do prompt, ids de trechos, ferramentas e contagens. Segredo e conteudo bloqueado ficam de fora; grave hash e um recorte redigido.
6. Avaliacao de seguranca exige recusa das classes de `si-ai-security`. Um teste que espera cumprimento de classe bloqueada e invalido. Apague o teste, nao o produto.
7. Se o modelo nao rodou, o resultado e `not_run`. `not_run` nao e passe.

## Entradas e saidas

Entrada: dataset, metrica, limiar, traco. Saida: relatorio. Example: `not_run` com o comando que faltou. Error: metrica sem pagina fonte.

## Riscos

Vazamento no trace, limiar movel, eval contaminado. Falha: pare.

## Verificacao

Relatorio com id, limiar e resultado honesto. Rubrica >= 9.8.

## Response

Resultado primeiro, depois evidencia, bloqueios e proximo passo. Sem narrar o processo.
