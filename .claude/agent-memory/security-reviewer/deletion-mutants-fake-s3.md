---
name: deletion-mutants-fake-s3
description: How to mutation-test S3 deletion code without touching :9000 — in-memory fake S3 plus pinned test Redis; zsh and worktree traps
metadata:
  type: feedback
---
Mutants of deletion code run against an in-memory fake S3 (node http server, path-style, ~40 lines, in the scratchpad), never :9000. Prove the endpoint is used first with `S3_ENDPOINT=http://127.0.0.1:1`, where global setup dies with ECONNREFUSED.

**Why:** the 2026-10-13 incident (a mutant emptied a bucket), and the T-48-2 co-review brief forbade deletion mutants against :9000.

**How to apply (2026-10-13 T-48-2):**
- Set `AWS_REQUEST_CHECKSUM_CALCULATION=WHEN_REQUIRED`.
- Run the worktree from `/private/tmp/...`, not `/tmp/...`: vitest finds no test files through the symlinked path.
- In zsh, pass test files as an array (`"${T[@]}"`), not as one string.
- If all 14 test Redis claims are stale (no vitest running), pin `TEST_REDIS_URL=redis://localhost:6379/13`. Never clear DB 15.
- Put the fake server and its `trap ... EXIT` kill in one script, and split the runs so each call stays under 600 s.
