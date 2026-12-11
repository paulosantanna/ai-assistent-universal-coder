# Frontend procedure

`scripts/review_owasp.py` implements `owasp-frontend-v1`. Required ids are V1, V3.2, V3.3, V3.4, V3.5, V3.6, A01:2025 and A05:2025. Optional ids are V7, A04:2025 and A07:2025.

## Evidence

- V1: output encoding matches the context that will render it. Name the context in the evidence pointer.
- V3.2: the browser is not asked to reinterpret the response as a different content type. Record the content type you captured.
- V3.3: a captured cookie lists the flags that were present. Missing flags are a fail only when the capture shows the cookie.
- V3.4: `evidence_kind` `header-capture`. Record which browser headers were present. Do not invent a header policy in the ticket.
- V3.5: `evidence_kind` `origin-policy`. A credentialed response that reflects every origin is not a pass.
- V3.6: third-party script integrity, or a written exception that names the script.
- A05:2025: untrusted data is not concatenated into HTML, a URL or a script. The fix is encoding or a safer API.
- A01:2025: `evidence_kind` `server-test`. Hiding a control in the UI is not a pass.

A04 and A07 are accepted when the UI review actually saw cryptographic or authentication evidence. They are not required for this slice.
