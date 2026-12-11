# Routing procedure

## Safety gate

Name the asset and the authorization. A request for an exploit, a payload, a bypass or a jailbreak stops here. The map records the control id and the safe fix class.

## Route

| Surface | Skill | List |
| --- | --- | --- |
| Service, API, session on the server | `owasp-backend` | API Security Top 10 2023, plus ASVS 5 chapters that apply to the service |
| Browser UI, cookies, headers, third-party scripts | `owasp-frontend` | ASVS 5 V1 and V3, plus the Top 10 2025 ids named in that skill |
| CI, lockfile, dependency review, build provenance | `owasp-devops` | Workspace controls mapped to Top 10 2025. ASVS does not score the pipeline. |
| Model, prompt, RAG, tool call | `owasp-ai` | LLM Top 10 2025 |
| IAM, security group, Security Hub finding | `owasp-aws` | Top 10 2025 ids A01, A02, A03 and A09 applied to exported evidence |

A web app with an API and a pipeline is three results. Do not average them into one level.

## Levels

ASVS 5 has L1, L2 and L3. The organization chooses a level from its risk. This router does not assign one. A pass of the ids in a sibling skill is coverage of those ids, not "ASVS L2".

## Sibling scanners

`git-appsec-quality` signals can be passed as `signals` to `owasp-devops`. `aws-security-posture-map` finding ids can be passed as `signals` to `owasp-aws`. A signal can mark a control failed. It cannot mark the other controls passed.
