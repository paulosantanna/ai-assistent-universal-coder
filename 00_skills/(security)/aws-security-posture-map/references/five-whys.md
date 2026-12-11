# Five whys for an AWS smell

## Five whys

1. Which account, which resource id, and which exported JSON shows the statement or the rule?
2. Why was the allow or the public CIDR introduced? Name the template, the console click or the generated policy.
3. Why did a pipeline or a review accept `Action *` or an administrative port open to the internet?
4. Why did Security Hub, Config or Access Analyzer not block the change before it attached?
5. Why will the next role or security group copy the same statement? Name the module or the stack.

## Staff questions

- Does the service authorization reference require `Resource *` for this action? If the reference was not opened, the finding stays a smell.
- Was the `Condition` tested, or only present? This script cannot tell those apart.
- Is the security group attached to a running instance in a public subnet, or is it an unused template? Attachment is a separate fact. Do not infer it.
- Which ASFF severity is the product's, and which priority came later from `cve-cvss-exposure-map`? Keep them in separate fields.
- What would falsify `public_admin_exposure`: a CIDR that is not `0.0.0.0/0` or `::/0`, or a port that is not administrative?
- Who can assume the role today, and is that principal outside the organization?
- What data class can the role read if the star allow is used as written?

IAM's own guidance is to start from the permissions the task needs and to remove unused access. Why 5 asks which template still starts from a star.
