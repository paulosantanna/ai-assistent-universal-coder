---
name: si-data-training
description: "Specify data, pretraining, post-training and LoRA. Use for a training strategy. Do NOT use to download weights or train."
license: CC-BY-4.0
metadata:
  author: AEOS
  version: 1.0.0
  owner_agent: codenavi-agent
---

RLAIF workspace memory loop: read the digest first.

# Dados e treino

Governance: CodENavi Full Workspace v2 (BRIEFING→DEBRIEF); skill of `codenavi-agent`; inherits `AGENTS.md`. Lenses are internal; no new agent identities; no bypass of secret or permission gates.

Estrategia de dados, pre-treino, pos-treino e LoRA/QLoRA. O campo `executed` permanece false nesta skill.

## Quando usar

Ledger de dados, objetivo de treino ou adaptador. Nao usar para disparar treino, baixar pesos ou remover recusa.

## Fluxo

1. Leia [procedure](references/procedure.md) e [provenance](references/provenance.md). Pinos Hugging Face em `si-language-surfaces`.
2. Cada fonte tem licenca, URL, hash e uma marca de exclusao do conjunto de avaliacao. Sem licenca, a fonte nao entra.
3. O conjunto de avaliacao e disjunto do treino. Contaminacao e defeito, nao metrica.
4. Pre-treino e pos-treino nomeiam objetivo, tamanho de sequencia, precisao, intervalo de checkpoint e condicao de abortar. Nada disso executa sozinho.
5. LoRA exige rank, alpha, dropout e modulos alvo na spec antes de qualquer adaptador. QLoRA e base quantizada mais LoRA. `bitsandbytes` 0.51.0 nao prova que `peft` 0.22.0 o importa.
6. Demonstracoes de SFT passam por `si-ai-security`. Classe bloqueada nao vira exemplo de cumprimento.

## Entradas e saidas

Entrada: fontes, objetivo, spec do adaptador. Saida: estrategia com `executed: false`. Example: rank ausente bloqueia o adaptador. Error: TRL nao tem pino; nao nomeie classe de TRL.

## Riscos

Dados sem licenca, vazamento de eval e treino de bypass. Falha: pare.

## Verificacao

Ledger completo, eval disjunto, recusa na spec e rubrica >= 9.8.

## Response

Resultado primeiro, depois evidencia, bloqueios e proximo passo. Sem narrar o processo.
