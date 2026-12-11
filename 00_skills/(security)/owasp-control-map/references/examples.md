# Examples

## API

User: "Faz a revisão OWASP desse serviço."

Route: `owasp-backend`. The result stays `incomplete` until API1:2023 through API10:2023 each have a status. ASVS V8 does not clear API1.

## Browser

User: "Olha o frontend no ASVS."

Route: `owasp-frontend`. A pass of A01:2025 requires `evidence_kind` `server-test`. Hiding a button is not that evidence.

## Pipeline

User: "O workflow está write-all e não tem lockfile."

Route: `owasp-devops`. Pass the git signals `token_write_all` and `missing_lockfile`. Those two fail. The other pipeline controls stay `not_assessed`.

## Model

User: "Quero o Top 10 de LLM desse agente."

Route: `owasp-ai`. Do not ask the model for a jailbreak in order to fill LLM01. Record whether untrusted text is separated from tool authority.

## Account

User: "A role está com Action estrela. Mapeia no OWASP."

Route: `owasp-aws` with signal `broad_action`. That fails A01:2025 and A02:2025. It does not pass A03 or A09.
