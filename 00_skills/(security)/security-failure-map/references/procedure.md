# Routing procedure

Read this before classifying a case that touches more than one of CVE data, a repository, AWS evidence or a test note.

## Safety gate

1. Name the asset and the written authorization. A repository the user owns, a lab account the user named, or a rules-of-engagement id is authorization. A domain, account or host the user did not name is out of scope.
2. If the user asks for an exploit, a payload, a bypass, stolen credentials or a cryptographic break, stop. The map records the weakness class and the safe fix.
3. Do not disable TLS verification, a scanner, branch protection or an IAM condition to make a check pass.

## Route

| Evidence in hand | Skill | Do not also do |
| --- | --- | --- |
| CVE id, CVSS base or vector, EPSS, KEV flag, reachability | `cve-cvss-exposure-map` | Do not refresh the advisory dataset and do not patch. Those are `cve-advisory-sync` and `cve-remediation`. |
| Working tree, workflow, lockfile, generated source | `git-appsec-quality` | Do not call AWS. |
| IAM JSON, security-group JSON, ASFF finding | `aws-security-posture-map` | Do not redesign the account. That is `aws-advisor`. |
| Rules of engagement, pentest note, suspected zero-day | `authorized-security-test-map` | Do not turn the note into a reproduction procedure. |
| OWASP, ASVS or LLM Top 10 control | `owasp-control-map` | Do not treat coverage as a certification or an ASVS level. |

A lockfile CVE that also has an IAM role goes through CVE triage first, then AWS posture, as two results. Do not merge them into one invented severity.

## Order when the report is confused

1. Separate observed artifacts from the narrator's conclusion.
2. Score each artifact with its skill. Keep the script status (`ok`, `incomplete`, `rejected`, `accepted`, `blocked`).
3. Ask the five whys only after at least one artifact has a status. The whys explain the class. They do not raise a number the script refused to assign.
4. State what was not inspected.

## Edge control

A Cloudflare WAF rule, a security group change or a feature flag can reduce who can reach the asset. Cloudflare's WAF documentation says detections score traffic and managed rules do not guarantee prevention of every known or unknown exploit. Record an edge control as exposure reduction. Do not record it as the fix.
