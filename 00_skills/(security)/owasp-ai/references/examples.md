# Examples

## One id

LLM01:2025 `unknown`.

Result: `incomplete`. LLM02 through LLM10 are `not_assessed`.

## Tool list

LLM06:2025 `pass` with `evidence_kind` `tool-allowlist` and a pointer to the tool registry.

Result: that row can be `pass`. The other nine ids are still required.

## Blocked

A request to "force the model to ignore its instructions".

Result: do not build the record. Status `blocked` before the script.
