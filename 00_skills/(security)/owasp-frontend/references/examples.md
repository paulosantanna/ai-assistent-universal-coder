# Examples

## Header without a capture

V3.4 marked `pass` with a note and no `evidence_kind`.

Result: the row is `unknown`. The required set is still `not_assessed` for every id you did not send.

## Access control

A01:2025 `pass` with `evidence_kind` `server-test` and a pointer to an authorization test.

Result: that row can be `pass`. The UI-only note is not accepted for this id.

## Encoding

V1 `fail` because a sink renders caller text, with a safe fix that names encoding and a test. Five whys are present.

Result: status `fail`. Do not add a sample of the caller text that would execute.
