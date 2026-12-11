# Five whys for a frontend gap

1. Which id failed, and which captured response or test shows it?
2. Why did the page emit that cookie, header or sink?
3. Why did the layout or component template omit the control?
4. Why was there no test that reads the response headers?
5. Why will the next page copy the same template?

A01 stays a server question. If the only evidence is the UI, the status is `unknown`, not a fail and not a pass.
