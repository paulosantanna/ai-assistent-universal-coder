# Provenance

Updated: 2026-12-10.

- AWS IAM best practices: grant only the permissions required to perform a task, then narrow managed policies and remove unused access. https://docs.aws.amazon.com/IAM/latest/UserGuide/best-practices.html
- IAM also documents that some actions require `Resource *` when the service has no resource-level permissions. https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_elements_resource.html
- Security Hub consumes findings as ASFF. https://docs.aws.amazon.com/securityhub/latest/userguide/securityhub-findings-format.html
- Cloudflare's edge is a separate exposure control, not an IAM fix. Managed rules do not guarantee prevention of every known or unknown exploit. https://developers.cloudflare.com/reference-architecture/design-guides/identity-gated-edge/

JEV Noul on 2026-12-10 scored the IAM least-privilege statement at 0.98 and the ASFF statement at 0.97. Those scores agree with the pages above. They are not a substitute for reading the exported policy. The key was not written into this package.

The smell list is a workspace heuristic. It is not IAM Access Analyzer and it does not know whether a security group is attached.
