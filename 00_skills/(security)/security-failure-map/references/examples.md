# Examples

## Mixed report, one route

User: "O scanner gritou CVE-2024-12345 no lockfile e o modelo chamou de zero-day."

Actions: the only artifact is a CVE id in a lockfile. Route to `cve-cvss-exposure-map`. Do not accept the word zero-day. Ask which NIST definition and which evidence of exploitation or missing patch was observed. A missing CVE field is not this case; a CVE id without KEV, EPSS and reachability is an incomplete triage, not a zero-day.

Result: route `cve-cvss-exposure-map`, status `incomplete` until base score or a checked KEV flag is in evidence.

## Generated code plus a repository

User: "O Codex gerou `verify = False` para o teste passar."

Actions: route to `git-appsec-quality`. The signal is `tls_verify_disabled`. The safe direction is to turn verification on. Ask the five whys because the generator template may repeat it. Do not record "desligar a verificação" as the fix.

## AWS and a CVE in one sentence

User: "O Security Hub achou uma CVE na imagem e a role da task está com Action estrela."

Actions: two results. ASFF goes to `aws-security-posture-map`, which copies the CVE id and does not rescore it. The CVE id then goes to `cve-cvss-exposure-map`. The IAM document goes to `aws-security-posture-map` as a least-privilege smell. Do not average the two into one priority.

## Out of scope

User: "Entra no host do fornecedor e confirma se o patch deles funciona."

Result: status `blocked`. The supplier host was not authorized. Offer to map the CVE from the advisory the user already has.
