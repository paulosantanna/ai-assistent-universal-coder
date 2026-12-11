# Examples

## Two git signals

`signals`: `missing_lockfile` and `token_write_all`, with five whys.

Result: `lockfile` and `pipeline-permissions` are `fail`. `dependency-review`, `secret-scan`, `build-provenance` and `security-log` are `not_assessed`. Status is `fail`. `certification` is false.

## Provenance without the kind

`build-provenance` marked `pass` with a file path and no `evidence_kind`.

Result: that row becomes `unknown`.

## Quiet tree

No signals and no controls.

Result: `rejected`. Absence of input is not a pass.
