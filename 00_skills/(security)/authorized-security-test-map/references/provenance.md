# Provenance

Updated: 2026-12-10.

- NIST CSRC zero-day attack: exploits a previously unknown vulnerability. https://csrc.nist.gov/glossary/term/Zero_Day_Attack
- NIST IR 8011-4: also uses zero-day when a disclosure still has no mitigation, and says the practical defenses in that window are restriction, secure configuration, isolation or removal. https://nvlpubs.nist.gov/nistpubs/ir/2020/NIST.IR.8011-4.pdf
- NIST SP 800-218: identify residual vulnerabilities and prevent the same class from returning. The fifth why is that outcome. https://nvlpubs.nist.gov/nistpubs/specialpublications/NIST.SP.800-218.pdf
- OWASP ASVS 5.0.0: requirements for application verification. Cite a requirement only after reading it. https://raw.githubusercontent.com/OWASP/ASVS/v5.0.0/5.0/OWASP_Application_Security_Verification_Standard_5.0.0_en.pdf
- OWASP LLM 2025 LLM01 and LLM05: prompt injection and improper output handling, used here as classes for `ai-output`, not as attack steps. https://owasp.github.io/www-project-top-10-for-large-language-model-applications/2_0_vulns/LLM01_PromptInjection
- Cloudflare WAF: managed rules do not guarantee prevention of every known or unknown exploit. An edge rule is exposure reduction. https://developers.cloudflare.com/reference-architecture/design-guides/identity-gated-edge/

JEV Noul on 2026-12-10 scored "a CVSS base of 10 proves a zero-day" at 0.02. KEV's "reliable evidence of active exploitation" wording scored 0.86, under the 0.9 bar, so the CISA page remains the authority for that sentence. The key was not written into this package.

This package has no exploit procedure and no cryptographic attack parameter. A request for either is out of scope.
