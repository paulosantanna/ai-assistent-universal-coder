# Blind-tester procedure

Read this after `plan` returns `gates`. Every agent task runs spec-driven, the-judge, the-fool, and blind-tester. A missing or failed gate returns `redo` and a new agent is invoked.

## Spawn contract

The implementer window builds the packet and starts a fresh tester agent. That context receives only this skill, `spec-driven`, `the-fool`, `the-judge`, the packet JSON, and the workspace path. It does not receive the implementer transcript, claimed test output, or a suggested verdict.

The new agent is a fresh run of `codenavi-agent`. No new agent identity is created.

## Charter

Write one check per observable outcome in the context request.

```json
{
  "oracle_source": "context_request",
  "user_request": "POST /login rejeita senha vazia",
  "checks": [
    {
      "id": "login-empty",
      "surface": "http",
      "method": "POST",
      "path": "/login",
      "oracle_quote": "POST /login rejeita senha vazia",
      "requested_behavior": "An empty password is rejected.",
      "expect": "HTTP 400 and no session."
    },
    {
      "id": "login-guard-code",
      "surface": "code",
      "path": "server.js",
      "oracle_quote": "POST /login rejeita senha vazia",
      "requested_behavior": "The login handler rejects an empty password.",
      "expect": "The handler returns before creating a session when password is empty."
    }
  ]
}
```

`oracle_source` stays `context_request`. Surfaces are `code`, `http`, `browser`, or `cli`. An HTTP check needs `method` and `path`. Neighbor charter freeze for functional e2e remains `tests-expert`.

## Commands

```bash
node "00_skills/(quality)/blind-tester/scripts/blind-tester.js" plan --request "..."
node "00_skills/(quality)/blind-tester/scripts/blind-tester.js" gates --spec-driven pass --judge pass --fool pass --blind-tester pass
node "00_skills/(quality)/blind-tester/scripts/blind-tester.js" packet --request "..." --workspace . --base-url http://127.0.0.1:3000 --out .aeos/blind-tester/packet.json
node "00_skills/(quality)/blind-tester/scripts/blind-tester.js" freeze --charter .aeos/blind-tester/charter.json --state .aeos/blind-tester/state.json
node "00_skills/(quality)/blind-tester/scripts/blind-tester.js" probe --url http://127.0.0.1:3000/login --method POST --body "{\"password\":\"\"}" --out .aeos/blind-tester/evidence/login-empty.json
node "00_skills/(quality)/blind-tester/scripts/blind-tester.js" verdict --charter .aeos/blind-tester/charter.json --state .aeos/blind-tester/state.json --outcome .aeos/blind-tester/outcome.json
```

`probe` accepts only `127.0.0.1`, `localhost`, or `::1`.

## Fool and Judge

1. Fool, evidence mode: which observation would falsify the claim that the request was met?
2. Fool, failure mode: empty input, wrong method, missing field, stale session, error body that still looks successful.
3. Judge: every FAIL cites `file:line` or the raw probe file. No praise, no implementer quote.

## Outcome

```json
{
  "checks": [
    { "id": "login-empty", "status": "pass", "score": 10, "evidence": ".aeos/blind-tester/evidence/login-empty.json" }
  ]
}
```

`verdict` exits 0 only on PASS with score 10. Score below 10, invented checks, bypass flags, and missing gates are FAIL. `gates` exits 4 with `redo` when a new agent must be invoked.
