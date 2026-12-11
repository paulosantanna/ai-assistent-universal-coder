# Five whys for a model gap

1. Which LLM id failed, and which design note or test pointer shows it?
2. Why did the feature give the model that tool, that log or that unbounded call?
3. Why did the agent template include the tool by default?
4. Why was there no test that the untrusted document cannot call the tool?
5. Why will the next agent copy the same tool list?

LLM01 and LLM06 are different. A trust boundary without a tool allow list leaves LLM06 open. Do not produce a jailbreak to make either one look urgent.
