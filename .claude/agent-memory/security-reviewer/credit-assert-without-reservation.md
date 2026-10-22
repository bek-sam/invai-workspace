---
name: credit-assert-without-reservation
description: Async credit-spending flows - assert-at-create with charge-in-job lets N requests pass the same balance check
metadata:
  type: project
---
2026-10-02 T-26-4: `photos.createSet` called `assertCredits(estimate)` but reserved nothing, and the render job charged without re-checking -> two sets on a one-set balance ended at -8 (S-51 Medium). Proved with `src/modules/photos/security.test.ts` as `it.fails` (flip to `it` with the fix), checked the failure reason by temporarily running it as plain `it`.
**Why:** "refuses before rows" reads as met in the card but doesn't bound spend when work is enqueued.
**How to apply:** on any create-then-job credit flow, ask "what do two fast creates do?" and "does the job re-check before the costly call?". Related [[ai-spend-per-round-pattern]].

2026-10-02 T-26-4 r2: verified fix pattern = commitments in create + per-company advisory lock as FIRST lock in charge tx + re-read balance after lock (READ COMMITTED). Prove races with Promise.allSettled creates + git-archive base run. Residual: claim step unlocked -> provider spend on voided renders.
