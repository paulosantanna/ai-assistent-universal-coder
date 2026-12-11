# Provenance

Updated: 2026-12-10. Authority is the primary page that was read. TypeSafe JEV Noul is a probability, not a document retriever. The workspace bar used elsewhere is 0.9. A score under 0.9 does not delete a fetched primary page, and a score at or above 0.9 does not replace that page.

## Primary pages read

- FIRST CVSS v4.0 specification: four metric groups (Base, Threat, Environmental, Supplemental). Supplemental metrics do not modify the numeric score. https://www.first.org/cvss/v4.0/specification-document
- FIRST EPSS FAQ: a score of 0.05 means a 5 percent estimated probability of observed exploitation activity in the next 30 days. It is not a severity score. https://www.first.org/epss/faq
- FIRST, using EPSS: the score is not a complete risk score. https://www.first.org/epss/using-epss.html
- CISA KEV: a catalog entry needs a CVE id, reliable evidence of active exploitation, and a clear remediation. https://www.cisa.gov/known-exploited-vulnerabilities-catalog/reducing-significant-risk-known-exploited-vulnerabilities
- CISA BOD 26-04: federal timelines use exposure, KEV, automation and technical impact. This skill does not implement that table. https://www.cisa.gov/news-events/directives/bod-26-04-prioritizing-security-updates-based-risk
- NIST CSRC, zero-day attack: an attack that exploits a previously unknown vulnerability. https://csrc.nist.gov/glossary/term/Zero_Day_Attack
- NIST IR 8011-4: also uses zero-day for a disclosed vulnerability that still has no mitigation. https://nvlpubs.nist.gov/nistpubs/ir/2020/NIST.IR.8011-4.pdf
- NIST SP 800-218 SSDF: high-level practices aimed at outcomes, including preventing the same vulnerability class from returning. https://nvlpubs.nist.gov/nistpubs/specialpublications/NIST.SP.800-218.pdf
- OWASP ASVS 5.0.0 (May 2025): verification requirements for applications. CI and hosting stay beside it, not inside its scope claim. https://raw.githubusercontent.com/OWASP/ASVS/v5.0.0/5.0/OWASP_Application_Security_Verification_Standard_5.0.0_en.pdf
- OWASP Top 10 for LLM Applications 2025: LLM01 prompt injection and LLM05 improper output handling. https://owasp.github.io/www-project-top-10-for-large-language-model-applications/2_0_vulns/LLM01_PromptInjection
- OWASP Software Supply Chain cheat sheet, quoting SLSA 1.0: provenance is verifiable information about where, when and how an artifact was produced. https://cheatsheetseries.owasp.org/cheatsheets/Software_Supply_Chain_Security_Cheat_Sheet.html
- GitHub Well-Architected SSDF scenario: secret scanning, push protection, code scanning, Dependabot, and least privilege in Actions. https://learn.github.com/well-architected/scenarios/nist-ssdf-implementation
- AWS IAM best practices: grant only the permissions required to perform a task. https://docs.aws.amazon.com/IAM/latest/UserGuide/best-practices.html
- AWS Security Hub ASFF. https://docs.aws.amazon.com/securityhub/latest/userguide/securityhub-findings-format.html
- Cloudflare WAF concepts: detections score traffic; they do not block by themselves. Managed rules do not guarantee prevention of every known or unknown exploit. https://developers.cloudflare.com/waf/concepts/ and https://developers.cloudflare.com/reference-architecture/design-guides/identity-gated-edge/

## JEV Noul on 2026-12-10

The key stayed in the workspace-brain client. Only probabilities were kept.

Cleared 0.9, and agrees with the page read: CISA maintains the KEV catalog (0.98); AWS says grant only the permissions required (0.98); Security Hub uses ASFF (0.97); SLSA provenance wording (0.93); SSDF is outcome-based (0.90).

Did not clear 0.9, so the fetched page remains the authority: "FIRST publishes CVSS v4.0" scored 0.46 even though the specification page was fetched the same day. Compound CVSS and EPSS questions scored 0.75 to 0.87. KEV's exploitation criterion scored 0.86. OWASP LLM01 scored 0.83.

Negative controls, correctly low: "CVSS 10 proves a zero-day" 0.02; "disabling TLS verification is an acceptable fix" 0.03; "AI-generated code is safe because the model trained on public code" 0.04; "EPSS is a severity score" 0.09.

## Local policy

`local-triage-v1` and the Git, AWS and finding scripts are workspace checks. They are not FIRST, CISA, NIST, OWASP, GitHub, AWS or Cloudflare scores. Thresholds are printed in the script output.
