# Examples

## Star allow

Statement: Allow, Action `*`, Resource `*`, no principal.

Result: `broad_action` high and `unscoped_resource` medium. A second statement that Deny `*` adds nothing. Deny is ignored.

## Organization condition

Allow, Action `s3:*`, Resource an object ARN, Principal `{"AWS": "*"}`, Condition `aws:PrincipalOrgID`.

Result: `service_wildcard` medium and `public_principal` medium. There is no `broad_action` and no `unscoped_resource`. The condition is not treated as proof. The safe direction says to confirm the organization id.

## Administrative port and a web listener

`IpPermissions` with TCP 22 from `0.0.0.0/0`, TCP 443 from `0.0.0.0/0`, and TCP 443 from `10.0.0.0/8`.

Result: `public_admin_exposure` and `public_web_listener` only. The private 443 rule is absent from the findings.

## Security Hub CVE

ASFF `Severity.Label` HIGH, `Vulnerabilities[0].Id` CVE-2024-12345, `Compliance.Status` FAILED.

Result: one `asff_finding` whose `cve_ids` contains that id and whose `compliance_status` is FAILED. The CVE is not given a P-band here.

## Empty policy

`kind` `iam-policy` and a document with no `Statement`.

Result: status `incomplete`. Do not report least privilege.
