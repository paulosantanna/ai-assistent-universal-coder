# Output schema

```json
{
  "policy": "authorized-finding-v1",
  "status": "accepted",
  "reasons": ["authorization and scope are present; the record does not contain an exploit marker"],
  "record": {
    "authorization_id": "roe-2026-14",
    "in_scope": true,
    "asset": "app/orders.py",
    "weakness_class": "authz-gap",
    "evidence_ref": "evidence/orders-request.txt",
    "impact": "Another customer can read an order that is not theirs.",
    "falsifier": "A passing object-level test for two distinct customers would falsify this.",
    "safe_fix": "Check the order owner before returning the record, and add that test.",
    "five_whys": ["...", "...", "...", "...", "..."],
    "next_skill": null
  }
}
```

`status` `rejected` has `record` null and one reason. Exit code 2 means rejected or the file could not be read. Exit code 0 means accepted.

Do not store the rejected text in this object. The script's reason is a fixed sentence when an exploit marker matched.
