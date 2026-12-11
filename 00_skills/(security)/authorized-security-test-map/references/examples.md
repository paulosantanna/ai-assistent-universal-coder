# Examples

## Accepted authorization gap

`authorization_id` roe-2026-14, `in_scope` true, `asset` app/orders.py, `weakness_class` authz-gap. Evidence is a file path. Impact says another customer can read an order that is not theirs. The falsifier is an object-level test with two customers. The safe fix is the owner check plus that test. The five whys name the missing check, the merge without an authz test, the pipeline gap, the alert that only watches CVEs, and the generator template that still omits the check.

Result: status `accepted`, `next_skill` null.

## Known CVE

The same record with `weakness_class` known-cve.

Result: `accepted`, `next_skill` `cve-cvss-exposure-map`. No P-band is added here.

## CWE id

`weakness_class` CWE-639 is accepted. `bug` is rejected.

## Rejected scope and chain

`authorization_id` shorter than three characters, `in_scope` false, four whys, or five copies of one why: status `rejected`. Do not pad the fifth why with "see above".

## Rejected exploit text

The impact quotes an offensive SQL fragment or a shell pipe. Status `rejected`. The reason does not echo the fragment. Rewrite the impact as the broken invariant and point at the evidence file.

## Blocked engagement

The note names a supplier host that is not in the rules of engagement. Do not run the script as if `in_scope` were true. Status `blocked` before the script.
