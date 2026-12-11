# Output schema

Rows use the Top 10 2025 id as both `id` and `owasp`. `certification` is false. A signal fail is not removed by a later pass.

```json
{"policy": "owasp-aws-v1", "status": "fail", "certification": false, "rows": [{"id": "A01:2025", "owasp": "A01:2025", "status": "fail", "evidence_ref": "signal:broad_action"}]}
```
