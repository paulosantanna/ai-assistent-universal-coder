# AI procedure

`scripts/review_owasp.py` implements `owasp-ai-v1`. Required ids are LLM01:2025 through LLM10:2025.

## Pass kinds

- LLM01:2025 `trust-boundary`: untrusted text, pages or files are separated from the instruction that grants tool use. Record the boundary. Do not include a string that tries to cross it.
- LLM05:2025 `output-check`: model output is checked before it reaches a shell, a query, HTML or a file write.
- LLM06:2025 `tool-allowlist`: the tools the model may call are listed, and the list is smaller than the user's own authority.

## The other ids

LLM02: secrets are not in the prompt, the retrieved text or the log. LLM03: the model, the tools and their versions are pinned. LLM04: fine-tune or embedding data has a source. LLM07: the system prompt is not treated as a secret vault. Do not ask the model to reveal it. LLM08: the index has an access check, not only a retrieval score. LLM09: a factual claim still needs a source the feature can show. LLM10: a quota or a cost cap exists and was observed.

A feature that assessed three ids is `incomplete`.
