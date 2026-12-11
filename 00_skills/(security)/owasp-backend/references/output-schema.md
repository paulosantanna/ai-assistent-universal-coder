# Output schema

`status` is `pass` only when API1:2023 through API10:2023 are all `pass`. `certification` is false even then. `fail` wins over `incomplete` when any row failed and the five whys are present. Exit code 2 means `rejected`.

```json
{"policy": "owasp-backend-v1", "status": "incomplete", "certification": false, "not_assessed": ["API2:2023"], "rows": []}
```
