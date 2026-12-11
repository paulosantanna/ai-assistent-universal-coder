# AWS procedure

`scripts/review_owasp.py` implements `owasp-aws-v1`. Required ids are A01:2025, A02:2025, A03:2025 and A09:2025. There is no separate OWASP cloud top 10 in this skill. These are the web-list ids that the exported evidence can speak to.

## Signals from aws-security-posture-map

| Signal | Effect |
| --- | --- |
| broad_action | fail A01 and A02 |
| service_wildcard, unscoped_resource, public_principal, notaction_allow | fail A01 |
| public_admin_exposure, public_cidr | fail A02 |
| public_web_listener | unknown A02, because a public web listener can be intentional |
| asff_finding | fail A03 |

A fail from a signal is kept even if the same id is later marked `pass`. A09 is not produced by the posture script. It stays `not_assessed` until a control uses `evidence_kind` `log-evidence`. A01 pass requires `evidence_kind` `policy-review`, and only when no signal already failed it.

This script does not call AWS and does not decide that `Resource *` is always a defect. That distinction stays in `aws-security-posture-map`.
