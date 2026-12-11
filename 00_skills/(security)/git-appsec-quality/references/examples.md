# Examples

## Generated TLS bypass

A file contains an assignment of `verify` to false and the marker `@ai-generated`.

Result: `tls_verify_disabled` at high, `ai_written_code` at info, and `ai_written_with_security_signal` at high. The fix is to turn verification on and to change the template. The ticket does not contain a request that disables verification "for now".

## Secret in a temp tree

A line contains an AWS access-key id. The JSON result names `aws_access_key`, the path and the line. The id string is absent from the JSON. The next action is rotation, outside this skill, through the runtime secret provider.

## Workflow

A workflow on `pull_request_target` uses `actions/checkout` with `github.event.pull_request` and sets `permissions: write-all`.

Result: `untrusted_checkout_candidate` and `token_write_all`. The safe direction is a `pull_request` workflow with read permissions, or a separate reviewed workflow. The result does not include a replacement workflow that checks out the untrusted ref.

## Quiet manifest

`package.json` next to `package-lock.json`, a workflow with a `permissions` block, and `yaml.load` only on a line that also names `SafeLoader`.

Result: none of `missing_lockfile`, `unpinned_token_permissions` or `unsafe_yaml_load`. That is not an application-security certification.

## Outside the root

A parent directory holds a token and the scan root is the child repository. The parent token is not a finding. Authorization is the root that was passed in.
