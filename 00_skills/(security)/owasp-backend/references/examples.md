# Examples

## One id

`controls`: API1:2023, status `unknown`.

Result: `incomplete`, `certification` false, API2 through API10 in `not_assessed`.

## Pass without the evidence kind

API1:2023, status `pass`, `evidence_ref` set, no `evidence_kind`.

Result: that row becomes `unknown`. The note says the pass requires `object-check` or `server-test`.

## Fail

API5:2023 fail, evidence pointer, safe fix "require the admin role and add a regression test", plus five different whys.

Result: status `fail`. The other API ids remain `not_assessed`.

## ASVS does not clear the API list

V8 pass with evidence, and no API ids.

Result: `incomplete`. V8 is an extra row. API1 through API10 are `not_assessed`.
