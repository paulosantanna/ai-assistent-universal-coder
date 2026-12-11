# Provenance

Updated: 2026-12-10.

- NIST SP 800-218: produce software with fewer vulnerabilities and stop the same class from returning. https://nvlpubs.nist.gov/nistpubs/specialpublications/NIST.SP.800-218.pdf
- OWASP ASVS 5.0.0: application verification requirements. This script is not that audit. https://raw.githubusercontent.com/OWASP/ASVS/v5.0.0/5.0/OWASP_Application_Security_Verification_Standard_5.0.0_en.pdf
- OWASP LLM 2025, LLM01 prompt injection and LLM05 improper output handling. Generated code and model output are in scope as review obligations, not as attack exercises. https://owasp.github.io/www-project-top-10-for-large-language-model-applications/2_0_vulns/LLM01_PromptInjection
- SLSA provenance, as quoted by the OWASP supply-chain cheat sheet: verifiable information about where, when and how an artifact was produced. A missing lockfile is a gap in that story, not a completed SLSA claim. https://cheatsheetseries.owasp.org/cheatsheets/Software_Supply_Chain_Security_Cheat_Sheet.html
- GitHub Well-Architected SSDF scenario: secret scanning, push protection, code scanning, Dependabot, explicit Actions permissions. https://learn.github.com/well-architected/scenarios/nist-ssdf-implementation

JEV Noul on 2026-12-10 scored "AI-generated source code is safe to merge solely because the model trained on public code" at 0.04, and "disabling TLS certificate verification is an acceptable fix" at 0.03. SSDF's outcome wording scored 0.90. The key was not written into this package.

The signal list is a workspace heuristic. It is narrower than CodeQL or secret scanning, and a quiet run is not those products' result.
