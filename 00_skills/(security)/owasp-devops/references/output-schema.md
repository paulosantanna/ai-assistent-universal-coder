# Output schema

Each row has `id`, `owasp`, `status`, `evidence_ref` and `note`. `owasp` is the Top 10 2025 id. `id` is the workspace control. Exit code 2 is `rejected`.

```json
{"policy": "owasp-devops-v1", "status": "fail", "certification": false, "rows": [{"id": "lockfile", "owasp": "A03:2025", "status": "fail"}]}
```
