# Five whys for a pipeline gap

1. Which control id failed, and which workflow file or scanner result shows it?
2. Why did the pipeline accept a missing lockfile, a broad token or an unscanned secret?
3. Why was that workflow copied without an explicit permissions block or a required check?
4. Why did the existing status check not fail the merge?
5. Why will the next repository reuse the same workflow template?

A03 and A08 can both be open. Say which control maps to which id. Do not merge them into "supply chain" without the control name.
