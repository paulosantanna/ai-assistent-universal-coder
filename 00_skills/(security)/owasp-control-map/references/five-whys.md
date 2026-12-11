# Five whys for an OWASP gap

Use this when any control is `fail`. "Unknown" stays unknown. It is not the fifth why.

## Five whys

1. Which control id failed, on which asset, and which evidence pointer shows it?
2. Why did the product accept that state? Name the missing check, not an attack step.
3. Why was the check absent from the template, the review or the pipeline gate?
4. Why did logging or the existing scanner not page a person for this id?
5. Why will the next service, screen, pipeline or model feature repeat it? Name the template.

## Staff questions

- Which published list and year is the id from? Do not mix API 2019 numbers with API 2023.
- Is this id required for the surface, or an optional ASVS chapter?
- What evidence kind would be allowed to call it a pass? A screenshot of a hidden button is not server authorization.
- What single test would falsify the fail?
- What was not assessed? Read `not_assessed` before telling anyone the review is done.
- Did generated code introduce the gap, and is the same pattern in other generated files?

If why 5 names a person, replace it with the template that still ships the gap.
