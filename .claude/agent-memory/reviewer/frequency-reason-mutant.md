---
name: frequency-reason-mutant
description: "most frequent error, tie to first" pickers: fixtures where the first failure is also the majority hide a first-failure mutant (T-56-3)
metadata:
  type: feedback
---
2026-10-14 T-56-3: a "most frequent failure text, tie goes to first" picker was tested with [majority, other, majority] and [other, majority-singleton]; the mutant "first failed error, ignore counts" survived. Always run that mutant and look for a fixture where the first failure is the minority.
**Why:** same shape as [[average-equals-actual-fixture]]: a fixture where two rules agree proves neither.
**How to apply:** any aggregate/selection rule with a tie-break; also ps eww grep matches your own shell (its command line names the worktree), so re-check PIDs before killing.
