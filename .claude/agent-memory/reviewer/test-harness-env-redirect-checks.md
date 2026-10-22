---
name: test-harness-env-redirect-checks
description: Reviewing vitest global-setup env redirects (IMAGING_URL, S3_BUCKET) and delete-plus-insert carry logic; known survivors and worktree artefacts (T-44-1, T-44-5)
metadata:
  type: feedback
---

2026-10-13 T-44-5 / T-44-1 (both approve):
- Deleting the `setup-env.ts` provide/inject assignment does NOT turn the worker test red: workers inherit `process.env` set by global-setup before they fork. Note it as defense in depth; the sharp mutant is "shell wins" in global-setup with a non-default shell value exported.
- AC "0 requests" proof: node stub on port 0 writing its count to a file, exported as the shell `IMAGING_URL` (gate shape), plus a positive control with `TEST_IMAGING_URL=<stub>` (import.test.ts hits it 3 times).
- Full suite in a /tmp worktree: besides `imaging/contract.test.ts` (uv ENOENT), analytics parity blocks `skipIf(!existsSync(SQL_DIR))` skip (15 tests, 1 file). Re-run those 4 files in the real repo to reconcile counts with the author's.
- Preview cleanup (`cleanupOldPreviewKeys`) re-checks references, so a mutant removing a carried-key exclusion survives; not blocking.

**Why:** these explained survivors and count gaps that otherwise look like weakened tests. **How to apply:** any card touching src/test/global-setup.ts env redirects or catalog updateDesign carry logic.

2026-10-13 T-45-3 (changes-required r1): port-rule guard survivors. (1) global-setup wiring (which live URLs reach the guard) is untested by unit tests; prove it with a worktree .env naming the stub port + shell IMAGING_URL on another port, then drop the spread. (2) default-port mutant `return "80"` survives same-scheme tests; probe cross-scheme `http://x:443` vs live `https://…`. Stub counter is in-memory: use deltas, not `echo 0 > cnt`.

2026-10-13 T-45-3 r2 (approve): both mutants red after the fix. A /tmp worktree of invai-backend needs `.env` copied in, or global-setup throws on a missing env var and vitest prints no "Tests" line (looks like a silent pass if you grep only for counts).
