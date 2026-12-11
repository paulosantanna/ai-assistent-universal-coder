# Output schema

```json
{
  "policy": "aws-posture-signals-v1",
  "status": "ok",
  "findings": [
    {
      "id": "broad_action",
      "severity": "high",
      "class": "least-privilege",
      "where": "Statement[1]",
      "safe_direction": "Replace Action * with the actions the workload uses. A broad allow is a smell, not a confirmed exploit."
    }
  ],
  "reasons": ["static smell test; not IAM Access Analyzer"],
  "uncertainties": []
}
```

An ASFF finding adds `title`, `types`, `compliance_status`, `resources` and `cve_ids`. Exit code 0 covers `ok` and `incomplete`. Exit code 2 covers `rejected`.

Do not put an access key, a secret key or a session token in the evidence file. If one is already there, stop, remove the file from the ticket, and rotate the key.
