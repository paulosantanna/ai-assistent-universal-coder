# Five whys and the questions a staff engineer asks

Read this when a finding is called a zero-day, when the same class has shipped twice, or when generated code is part of the story. Answer from evidence. "Unknown" is an answer. A guess is not.

## Five whys

1. What failed, on which asset, at which time, and which artifact shows it?
2. Why did the control that should have rejected that state accept it?
3. Why was that control missing, optional, or able to be skipped in the system that shipped?
4. Why did detection not page a person before impact? Name the telemetry that was absent.
5. Why will the same class return after this patch? Name the template, module, pipeline or account pattern that still produces it.

If why 5 is "a person was careless", replace it with the system that made that change easy to ship. Stop at five. Do not add a sixth why to reach a person to blame.

## Questions before raising severity

- What single observation would falsify this finding?
- Which zero-day definition is in use? The NIST CSRC glossary defines a zero-day attack as an attack that exploits a previously unknown vulnerability. NIST IR 8011-4 also uses "zero-day" for a vulnerability that has been disclosed but still has no mitigation. Those definitions are not interchangeable. The absence of a CVE id matches neither definition by itself.
- Is the vulnerable component on a reachable path, or only present in a lockfile?
- What is the trust boundary: anonymous internet, authenticated user, CI token, build host, model tool, or a dependency maintainer?
- What data class moves if the control fails?
- What is the smallest change that restores the invariant, and which test fails if that change is reverted?
- Did an AI coding tool write the pattern? If it did, where else did that tool write the same pattern?
- Which edge control only reduces exposure? Name it separately from the fix.
- What did this review not look at?

## Rejected moves

- Writing an exploit, payload, bypass, credential-theft step or cryptographic break so the finding looks "more real".
- Inventing a CVSS number, an EPSS value, a KEV membership or a package version.
- Treating a model score below the workspace bar as permission to delete a primary source that was fetched. The provenance file records where that happened.
