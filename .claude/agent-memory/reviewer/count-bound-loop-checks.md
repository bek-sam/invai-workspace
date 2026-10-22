---
name: count-bound-loop-checks
description: Reviewing "keep calling until refused, fail after N successes" test loops - growth-rate check vs multi-token charges, and how to probe the message path
metadata:
  type: feedback
---
2026-10-13 T-52-2: a time-growing count bound (`burst + elapsed/refill + 2`) only fires if successes outgrow it. When one call charges k tokens and lasts longer than one refill (5-placement QA: 4.3 s vs 4 s refill), a never-refused mutant hangs to the vitest timeout and skips `finally` (scaled timing leaks). Compare per-case call duration with the refill before trusting "fails with a message".
Probing by deleting the refusal counter in the test is NOT a never-refused mutant (the real limiter still caps successes, so it always hangs); a router mutant that removes every RATE_LIMITED also breaks the victim path. Reason it out instead of burning 10 min of runs.
**How to apply:** any flaky-test card that swaps a time bound for a count bound. See [[busy-budget-and-followup-job-checks]].
