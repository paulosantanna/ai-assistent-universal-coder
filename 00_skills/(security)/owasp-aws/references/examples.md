# Examples

## Star allow

`signals`: `broad_action`, with five whys.

Result: A01:2025 and A02:2025 are `fail`. A03 and A09 are `not_assessed`. Status is `fail`.

## Web listener

`signals`: `public_web_listener`.

Result: A02:2025 is `unknown`, not `fail`. The other required ids are `not_assessed`. Status is `incomplete`.

## Logging

A09:2025 `pass` with `evidence_kind` `log-evidence` and a pointer to the trail that was read.

Result: that row can be `pass`. It does not clear A01.
