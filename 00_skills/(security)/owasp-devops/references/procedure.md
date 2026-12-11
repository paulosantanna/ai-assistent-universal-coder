# DevOps procedure

`scripts/review_owasp.py` implements `owasp-devops-v1`. ASVS 5 says the standard does not dictate the CI/CD pipeline. These controls sit beside ASVS. They are mapped to Top 10 2025 ids.

| Control | OWASP id | Pass evidence_kind | Fail from git signal |
| --- | --- | --- | --- |
| lockfile | A03:2025 | any pointer | missing_lockfile |
| dependency-review | A03:2025 | advisory-tool | none |
| secret-scan | A02:2025 | scanner-result | aws_access_key, private_key_banner, assigned_secret |
| pipeline-permissions | A08:2025 | workflow-text | token_write_all, untrusted_checkout_candidate, unpinned_token_permissions |
| build-provenance | A08:2025 | provenance | none |
| security-log | A09:2025 | log-evidence | none |

A signal marks its control `fail` and leaves every other control `not_assessed`. A provenance pass is a pointer to a signed build or a generated provenance document, not a claim that SLSA was achieved. Secret scanning is the GitHub or equivalent control actually run, not this script.

Do not weaken `permissions`, delete a lockfile, or skip a scanner to change the status.
