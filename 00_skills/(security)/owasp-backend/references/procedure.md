# Backend procedure

`scripts/review_owasp.py` implements `owasp-backend-v1`. Required ids are API1:2023 through API10:2023. Optional ASVS 5 chapters, which do not clear an API id, are V2, V4, V5, V6, V8, V9, V10, V11, V12, V13, V14 and V16.

## What a pass may use

| Id | evidence_kind | Evidence that counts |
| --- | --- | --- |
| API1:2023 | object-check or server-test | A test that two principals cannot read each other's object by id. |
| API2:2023 | authn-test or server-test | A test of the authentication mechanism, not the presence of a login screen. |
| API3:2023 | field-allowlist or server-test | The write path names the fields it accepts. |
| API5:2023 | function-check or server-test | An administrative function rejects a caller without that role. |

Any other required id still needs an `evidence_ref`. A pass with an empty pointer becomes `unknown`. API4 is a limit on work per request. API6 is a business-flow limit. API7 is an allow list for URLs the server fetches. API8 is reviewed configuration. API9 is an inventory of hosts and versions. API10 is validation of third-party responses with the same care as caller input. None of these is demonstrated with an attack.

## Safe direction

Add the missing check and a regression test that uses two fixtures. Do not put a request that abuses the gap into the ticket.
