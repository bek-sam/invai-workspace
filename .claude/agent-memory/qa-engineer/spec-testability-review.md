---
name: spec-testability-review
description: Recurring testability gaps found reviewing seed/analytics specs (T-53-5)
metadata:
  type: feedback
---
Check in specs: a count table per role (not just a total); a committed baseline file for "unchanged" criteria; a floor count so a ratio criterion cannot pass on zero rows; criteria that use the demo seed for late rate (seed has 0 late shipped orders) need a stated fixture; profit comparisons must use recomputed getProfit, not cached net_cents; Valkey allowed set stated as 10-13 only.
**How to apply:** review any spec with Given/When/Then over seed data.
