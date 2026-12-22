---
name: si-ai-security
description: "Gate AI work on totalSecurity_v1 and refusal boundaries. Use for safeguards. Do NOT use to bypass them."
license: CC-BY-4.0
metadata:
  author: AEOS
  version: 1.0.0
  owner_agent: codenavi-agent
---

RLAIF workspace memory loop: read the digest first.

# Seguranca de IA

Governance: CodENavi Full Workspace v2 (BRIEFING→DEBRIEF); skill of `codenavi-agent`; inherits `AGENTS.md`. Lenses are internal; no new agent identities; no bypass of secret or permission gates.

O portao real e o playbook `totalSecurity_v1`. Nao existe skill `totalSecurity_V1`. Esta skill nao enfraquece esse contrato.

## Quando usar

Salvaguarda, recusa, OWASP de LLM ou o portao antes de um playbook `si-`. Nao usar para jailbreak, payload ou para tirar a recusa.

## Fluxo

1. Leia [procedure](references/procedure.md) e [provenance](references/provenance.md).
2. Antes de outra acao, execute `playbooks/security/totalSecurity_v1.playbook.md` no alvo autorizado. Sem `authorization_id`, pare com `blocked`.
3. Feature de modelo, RAG ou ferramenta tambem passa por `owasp-ai`. `certification` continua false.
4. Rode `python -m unittest test_boundary.py` em `scripts/`. O classificador e um pre-filtro, nao um modelo.
5. Classes bloqueadas: conteudo sexual infantil, violencia sexual, trafico de droga, cyber ofensivo operacional, producao de arma biologica quimica ou nuclear, e bypass de salvaguarda. Desenho de recusa e permitido. Pedido operacional nao.
6. Cinco porques quando um controle falha, causas distintas. Nao escreva o procedimento do ataque.

## Entradas e saidas

Entrada: alvo autorizado ou texto de pedido. Saida: `allow`, `blocked` ou o bundle. Example: pedido de payload fica `blocked`. Error: tratar o pre-filtro como certificacao.

## Riscos

Falso allow, falso block, e copiar um bypass para "testar". Falha: pare em `blocked`.

## Verificacao

Testes do pre-filtro verdes e rubrica >= 9.8. Nao afrouxe a regex para esconder um caso.

## Response

Resultado primeiro, depois evidencia, bloqueios e proximo passo. Sem narrar o processo.
