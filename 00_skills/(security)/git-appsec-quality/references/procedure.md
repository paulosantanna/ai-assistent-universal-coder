# Git and application signals

`scripts/review_git_signals.py` and `scripts/review-git-signals.js` implement `git-appsec-signals-v1`. They read an authorized tree. They skip `.git`, `node_modules`, `vendor`, `dist`, `target`, virtualenvs, `__pycache__`, and any path `git check-ignore` rejects. A tracked file outside those paths is still scanned. They do not follow symlinks. A file over 1 MB or that is not UTF-8 becomes a coverage finding, not a silent pass. Output stops at 200 findings and sets `truncated`.

## What a signal means

| Id | Class | Safe direction |
| --- | --- | --- |
| `aws_access_key`, `private_key_banner`, `assigned_secret` | credential_material | Remove it, rotate it, store the replacement in a runtime secret provider. The value is not copied into the result. |
| `tls_verify_disabled` | crypto-failure | Turn verification on. |
| `unsafe_yaml_load` | unsafe-parser | Use `yaml.safe_load` for untrusted YAML. A line that already names `SafeLoader` is not flagged. |
| `untrusted_pickle` | unsafe-parser | Do not unpickle untrusted bytes. |
| `dynamic_eval` | code-execution-sink | Do not evaluate untrusted strings. |
| `weak_md5` | crypto-failure | MD5 is not a password hash and not an integrity construction against an adversary. Use the platform password-hash or AEAD API after reading its current docs. |
| `ecb_mode` | crypto-failure | ECB is not an acceptable mode for confidential data. Use an AEAD construction from a reviewed library. |
| `html_sink` | output-sink | `dangerouslySetInnerHTML` is an untrusted HTML sink. Encode or avoid it. |
| `untrusted_checkout_candidate` | ci-trust | `pull_request_target` together with `actions/checkout` and `github.event.pull_request` needs a human review. Do not run untrusted pull-request code with a privileged token. |
| `token_write_all` | ci-trust | Replace `write-all` with the permissions the job uses. |
| `unpinned_token_permissions` | ci-trust | Add an explicit `permissions` block. |
| `missing_lockfile` | supply-chain | Commit the lockfile the install actually uses. |
| `ai_written_code` | review-obligation | Generated code gets the same review as handwritten code. Severity stays `info` until another high signal is in the same file, which adds `ai_written_with_security_signal`. |

Placeholder assigned secrets (`example`, `changeme`, `password`, `redacted` and the same short list in the script) are not findings.

## What this does not prove

No signal does not mean the repository is safe. The script does not run CodeQL, Dependabot or secret scanning. GitHub's SSDF guidance treats those as separate controls: secret scanning, push protection, code scanning and a lockfile that Dependabot can update. Record them as present or absent only when their settings were actually inspected. Do not infer them from a quiet script run.

OWASP LLM05 is the class behind an unsanitized model sink: model output that reaches a shell, a query or HTML. The script flags a few of those sinks by API name. It does not try the attack.

ASVS 5.0.0 is the requirement catalog for the application. This script is not an ASVS audit. When the user asks for a level, map each signal to the requirement you actually read, or leave the requirement id unknown.
