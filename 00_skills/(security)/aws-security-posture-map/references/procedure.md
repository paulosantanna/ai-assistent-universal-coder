# AWS evidence procedure

`scripts/review_aws_posture.py` and `scripts/review-aws-posture.js` implement `aws-posture-signals-v1`. Input is a local object. There is no AWS API call. The result is a smell test. AWS documents IAM Access Analyzer as the tool that validates policy and generates a narrower policy from CloudTrail. This script does not replace that tool.

## IAM

Only `Effect: Allow` is scored. A Deny of `*` is not a finding.

- `broad_action` (high): Action is `*` or `*:*`.
- `service_wildcard` (medium): Action ends in `:*`, such as `s3:*`, and is not the star above.
- `unscoped_resource` (medium): Resource is exactly `*`. Some actions require `Resource *` because the service has no resource-level permission. The safe direction says to confirm that in the service authorization reference before calling it a defect. An ARN that contains a star inside one segment, such as a bucket object ARN, is not this finding.
- `public_principal` (high): Principal is `*` or a map whose value is `*`, and there is no `Condition`. With a non-empty `Condition`, severity is medium. The script does not evaluate the condition. Confirm it is the intended account, organization or source boundary.
- `notaction_allow` (medium): Allow plus `NotAction`. List the actions that are required instead.

## Security group

Public CIDRs in this check are `0.0.0.0/0` and `::/0`. The evidence may be a simple `rules` list or EC2 `IpPermissions`.

- `public_admin_exposure` (high): a public CIDR on port 22 or 3389, on every port, or on protocol `-1`.
- `public_web_listener` (info): a public CIDR on port 80 or 443 only. A web server can be intentional. Say whether the listener was observed on a public subnet or only in a template.
- `public_cidr` (medium): any other public port.
- A private CIDR produces no finding. That is not a proof the instance is safe.

## ASFF

The finding needs `Id` or `Title`. The script copies severity label, types, compliance status, resource ids and CVE ids found under `Vulnerabilities[].Id`. It does not invent a CVE. Missing CVE ids add `no_cve_in_evidence`. The next skill for a copied CVE id is `cve-cvss-exposure-map`.

## Account design

Choosing accounts, networks or a landing zone is `aws-advisor`. This skill scores the JSON the user already exported.
