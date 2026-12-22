# RLAIF procedure

## Gate

```bash
py -3 rlaif_cycle.py plan --request "..." --files a.py,b.py,c.py --lines 120
```

Read the digest, then run spec-driven, the-judge, the-fool, and blind-tester. Pass those gate results to `plan`. Audit only when `action` is `audit`. Heavy signals: explicit request, three or more files, 80 or more lines, security or architecture paths, failed tests, a known learned error, a missing gate, or a failed gate.

## Packet, request, audit

```bash
py -3 rlaif_cycle.py packet --request "..." --diff-file .rlaif/diff.txt --rules-file .notebook/rlaif-digest.md --spec-driven pass --judge pass --fool pass --blind-tester 10 --out .rlaif/packet.txt
py -3 rlaif_cycle.py request --packet .rlaif/packet.txt
py -3 rlaif_cycle.py audit --packet .rlaif/packet.txt --out .rlaif/verdict.json
```

The dry-run request must show thinking disabled and effort high. The packet cap is 24,000 characters.

`audit` reads `ANTHROPIC_API_KEY` from the runtime. Never persist the key.

## Correction and memory

The generator applies `corrections`. One re-audit is allowed. Then stop.

```bash
py -3 rlaif_cycle.py learn --verdict .rlaif/verdict.json --workspace .
```

Reject missing evidence and secrets. Promote a blocker immediately. Promote any other finding after the same fingerprint appears twice. Digest cap: 30 rules, 4,000 characters.
