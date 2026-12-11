---
id: siEmbedSystem_v1
version: 1
owner_agent: codenavi-agent
kind: playbook
updated: 2026-12-11
---

# Encaixar IA num sistema existente

Contrato: [CONTRACT.md](CONTRACT.md). Alvo: SAP, CRM, ERP ou qualquer aplicacao nomeada. Sem o nome do sistema e o dono do dado, pare.

O modelo nao recebe credencial de escrita no sistema de registro.

## Portoes

1. `totalSecurity_v1` no repositorio da aplicacao e no repositorio do adaptador, se forem dois.
2. `spec-driven` descreve a fronteira. `spec-driven-lean` congela timeout, idempotencia e falha parcial como cheques.
3. `the-fool` na decisao de onde a escrita acontece. Escrita pelo modelo recebe `REPENSAR`.
4. `the-judge` no diff do adaptador, ou `self-verified` sem PR.
5. `si-sdd` antes de codigo de integracao.
6. `chromatic-mega-brain` le o contrato que a aplicacao ja tem. Nao invente o conector.
7. `delegation-auditor`: policy, scope, capabilities e risk da lente de integracao. A lente nao vira agente.
8. cinco porques se um comando duplicar ou gravar no lugar errado.
9. `staff-tdd-code-builder` testa timeout, chave repetida e falha parcial contra o adaptador, nao contra um stub do comportamento sob teste.
10. EDD mede a tarefa de negocio com o limiar da spec. Sem limiar, nao ha rollout.
11. Rubrica abaixo de 9.8 impede o encaixe.

## Passos de dominio

### B1 — Fronteira

- Skill: `si-system-composition`.
- Saida: `auth`, `command`, `idempotency_key`, `timeout_ms`, `partial_failure`, `system_of_record`.
- Bloqueio: versao do SAP, CRM ou ERP chutada. O conector fica `uncertain` ate a pagina dessa versao ser lida. `si-language-surfaces` nao tem esse pino.

### B2 — Modelo

- Skills: `si-model-surface` ou `si-rag-stack` ou `si-agent-graphs`, as que a spec citar.
- Saida: o adaptador chama o modelo e a aplicacao grava. Allowlist se houver ferramenta.
- Bloqueio: segredo da aplicacao dentro do prompt ou do trace.

### B3 — Rollout

- Flag off. Avaliacao `pass` antes de ligar. Rollback `not_rehearsed` se ninguem ensaiou.
- Bloqueio: ligar a flag no mesmo dia do primeiro patch sem o relatorio.

## Aceite

Contrato de fronteira versionado, modelo sem escrita direta, flag e rollback declarados.
