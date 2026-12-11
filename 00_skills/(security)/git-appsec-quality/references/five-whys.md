# Five whys for a repository signal

Use this when a high signal is in generated code, or when the same id appears twice.

## Five whys

1. Which file and line, and which command or review showed it?
2. Why did that API or token scope get written? Name the test, the template or the generator prompt if one is in the file.
3. Why did review or CI accept it? Name the missing check: secret scanning, a permissions block, a lockfile, a test that forbids the API.
4. Why was there no alert before merge? Name the control that was off, not "nobody noticed".
5. Why will the next generated file repeat it? Name the template, the skill or the copied workflow.

## Staff questions

- Is the credential still valid? The map does not need the value to ask that. Rotation is the action.
- Which package manager does production install with? A missing lockfile for a manifest that production does not use is a weaker signal. Say which install you observed.
- Does `pull_request_target` check out a reviewed ref, or a ref that arrives with the pull request? Read the current GitHub docs before calling the workflow safe. Do not add a workflow that demonstrates the bad checkout.
- Is MD5 or ECB used for a non-secret identifier? Still record it. The safe direction is to replace it where confidentiality or adversarial integrity matters, not to publish an attack.
- Where else did the same generator write `verify = False`, `pickle.loads` or `write-all`?
- What would falsify the signal: a `SafeLoader` on the same line, an explicit `permissions` block, or a lockfile beside the manifest?

SSD asks producers to stop the same class from returning. Why 5 is that practice. A one-line patch that leaves the template in place fails why 5.
