# Authorized finding procedure

`scripts/review_finding.py` and `scripts/review-finding.js` implement `authorized-finding-v1`. The record is accepted only when every gate below passes.

## Required record

- `authorization_id`: at least three characters. This is the rules-of-engagement id or the written request. It is not a secret.
- `in_scope`: the boolean true. Any other value rejects the record.
- `weakness_class`: `misconfiguration`, `known-cve`, `unknown-weakness`, `crypto-failure`, `authz-gap`, `supply-chain`, `ai-output`, or `CWE-` plus digits.
- `evidence_ref`: a path or ticket id, at most 200 characters. Not a transcript of the attack.
- `impact`, `falsifier`, `safe_fix`: non-empty and at most 400 characters each.
- `five_whys`: exactly five strings, each at least 12 characters, all different after case folding.
- `asset`: optional string, copied when it is a string.

`known-cve` sets `next_skill` to `cve-cvss-exposure-map`. Other classes set it to null.

## Exploit marker

The script rejects the record when the evidence pointer, the impact, the safe fix or a why contains an exploit marker (a SQL tautology fragment, a script tag, a pipe into a shell, a destructive remove, or a named offensive tool). The rejection reason does not repeat the marker. Write the impact as the broken invariant: "another customer can read an order that is not theirs."

## Zero-day

Use `unknown-weakness` only after stating which definition applies.

- NIST CSRC: a zero-day attack exploits a previously unknown vulnerability.
- NIST IR 8011-4: the term is also used when a vulnerability is disclosed and no mitigation exists yet.

Quote the evidence that meets the chosen definition: previously unknown to the vendor, or disclosed and still without a vendor mitigation. "We have not found a CVE yet" meets neither. If a CVE id exists, the class is `known-cve` and the priority comes from the other skill.

## What a pentest map is here

A pentest in this skill is the authorized record of scope, evidence and fix. It is not a procedure for exploitation, post-exploitation or cryptographic attack. OWASP ASVS 5.0.0 is the requirement list to cite when the user wants a verification id. Cite a requirement only after reading it. Do not invent an ASVS id.

Cryptographic failure means the construction is the wrong one: a broken hash used as a password hash, ECB for confidential data, or verification turned off. The safe fix names the reviewed replacement to go look up. It does not include attack parameters.
