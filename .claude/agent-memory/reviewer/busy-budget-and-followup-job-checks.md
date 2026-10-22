---
name: busy-budget-and-followup-job-checks
description: T-43-3 checks - per-call vs per-turn wait budgets over a placement loop, follow-up jobs that throw on "down" exhaust default 5 attempts in ~30 s, early read masks the FOR UPDATE re-check, error-mapping survivors
metadata:
  type: feedback
---

2026-10-12 T-43-3 (QA fairness lease/allowance, changes-required r1):
- A "total at most N s" wait budget passed per call (`qaCheck(input, {budgetMs})`) inside `for (const file of files)` multiplies by placements (up to 5). Probe: vi.mock the client with `createImagingClient(url, t, "", fakeSleep)`, set stub busy before each call and free it after k fake sleeps; sum sleeps (48 s for 2 placements vs 25 s promised).
- A follow-up job that `throw new Error("imaging down")` with no options gets DEFAULT_JOB_OPTIONS (5 attempts, exp 2 s) = ~30 s window, then final fail; jobId then dedupes re-enqueue for 7 d ([[jobid-dedupe-blocks-retry]]). Ask for redelay/skip-with-bound instead.
- Job does an early unlocked guard read, then re-checks under FOR UPDATE: tests that change state before the job runs hit the early check, so the locked re-check survives mutation ([[layered-guard-side-effect-checks]]). Mutate the locked line alone.
- Router error mapping (imaging 429 -> RATE_LIMITED) survived mutation; a probe proved the code right, but flag the missing test.
- Mutation loop: git archive copy, copy the real .env (a closed S3_ENDPOINT fails global-setup bucket creation and vitest then says "No test files found"), perl -0pi with \Q..\E, cmp to confirm the mutant applied, restore from .orig.

**Why:** these were the gaps the author's 20 green tests didn't show. **How to apply:** any card with retry budgets, deferred follow-up jobs, or lock-then-recheck guards.

2026-10-13 T-43-3 r3 (S-81 cooldown): when mutating a Lua script, keep it valid Lua. `return x` followed by `return 0` is a compile error, the eval throws, fail-open swallows it, and the "mutant" tests something else. Flip the condition instead (`~= 'nobody'`). Real-timing fairness tests land on a 5 s retry grid: report which step and the margin, not just green.

2026-10-13 T-44-2 (scaled S-81 bounds, approve): when a timing test scales by f with a fixed slack s, compute the real-time-equivalent bound B/f (30 s became 34 s) and check the bug mutant still lands above B + s (min 20.17 vs 19 s). Measured overhead = result - f x real-time result (14.670 vs 0.5 x 29.35, so about 0). perl s/// with \Q still interpolates `${var}` in TS template literals; escape `\$\{` or the mutant silently fails to apply (check with grep/cmp).

2026-10-13 T-46-3 (allowance refund, changes-required r1): a refund/charge test that calls `release({busy, ran})` by hand leaves the `ran` plumbing (service sets a WeakMap on the error, router/job read it) untested; mutant `set(err, 0)` stayed all green. Probe: multi-placement design, stub.script=[false,true], run through the job and the router give-up, read `qa:rate:design:<id>` tokens. Check plumbing, not just the API, for any accounting control.
