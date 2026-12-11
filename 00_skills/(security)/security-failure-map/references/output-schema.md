# Output schema

Return one JSON object. Do not add a payload, a secret, or a step that would make an attack succeed.

```json
{
  "skill": "security-failure-map",
  "status": "ok",
  "authorization": "repo the user named",
  "routes": [
    {"skill": "cve-cvss-exposure-map", "status": "incomplete", "priority": null, "evidence": ["package-lock.json"]}
  ],
  "unknowns": ["EPSS was not in the evidence"],
  "not_inspected": ["production host", "AWS account"],
  "blocked_reason": null
}
```

`status` is `ok`, `incomplete` or `blocked`. A blocked request has empty `routes` and a `blocked_reason`. Priorities come from the sibling script. This router does not invent one.
