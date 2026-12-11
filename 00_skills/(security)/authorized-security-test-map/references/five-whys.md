# Five whys for an authorized test

The five answers are part of the record. The script rejects a chain that repeats one sentence or uses a label shorter than 12 characters.

## Five whys

1. What did the authorized test observe, on which in-scope asset, and where is the evidence pointer?
2. Why did the control accept that state? Name the missing check, not the payload.
3. Why was that check absent in the build that shipped? Name the review, the generator or the exception.
4. Why did logging or a test not catch the class before the engagement?
5. Why will the next change recreate the class? Name the template or the shared module.

## Staff questions

- What is the written authorization, and which host or account is named as out of scope?
- What single observation would falsify the impact?
- If this is called a zero-day, which of the two NIST wordings is meant, and which sentence of evidence meets it?
- Is the weakness a known CVE, a misconfiguration, or an unknown class? Those three do not share a priority formula.
- What data class moved, if any was shown, without copying the data into the ticket?
- What is the smallest fix that restores the invariant, and which regression test fails if the fix is reverted?
- Did a model write the vulnerable code, and is `ai-output` the class because of that, or a guess?
- Which edge control, if any, only reduces who can reach the asset until the fix ships? Cloudflare's WAF docs say managed rules do not guarantee prevention of every known or unknown exploit. Record that limit.
- What did the engagement not test?

A finding without a falsifier is a hypothesis. The field can say what evidence is still missing. It cannot be empty.
