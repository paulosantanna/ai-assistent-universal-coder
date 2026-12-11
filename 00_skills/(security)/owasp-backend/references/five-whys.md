# Five whys for a backend gap

1. Which API id failed, on which route, and where is the test or the code pointer?
2. Why did that route accept the caller's id, field or role without the check?
3. Why did the handler template or the generated route omit the check?
4. Why did the existing tests cover the happy path and not a second principal?
5. Why will the next generated route omit it again? Name the template.

A pass of V8 Authorization does not answer API1. If both are open, say both. Do not collapse them into "access control".
