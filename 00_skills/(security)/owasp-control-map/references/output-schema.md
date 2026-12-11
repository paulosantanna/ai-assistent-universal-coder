# Output schema

```json
{
  "skill": "owasp-control-map",
  "status": "incomplete",
  "routes": [{"skill": "owasp-backend", "status": "incomplete", "not_assessed": ["API2:2023"]}],
  "certification": false,
  "blocked_reason": null
}
```

`status` is `pass`, `fail`, `incomplete` or `blocked`. `certification` is always false. A blocked request has an empty `routes` list.
