# Output schema

```json
{
  "policy": "git-appsec-signals-v1",
  "status": "ok",
  "findings": [
    {
      "id": "tls_verify_disabled",
      "severity": "high",
      "path": "src/client.py",
      "line": 12,
      "class": "crypto-failure",
      "safe_direction": "Turn TLS verification on. Disabling it is not a fix."
    }
  ],
  "reasons": ["signals are review smells, not confirmed exploits"],
  "truncated": false
}
```

`status` `rejected` means the path is not a directory. Exit code 2 is reserved for that case. A finding list can be empty on exit 0. Empty means none of these patterns matched. It does not mean the application is secure.

Credential findings do not grow extra fields for the matched text. If a result contains a live secret, that result is a defect in the scan. Delete the output and rotate the credential.
