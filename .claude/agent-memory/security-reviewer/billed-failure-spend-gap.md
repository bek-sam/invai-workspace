---
name: billed-failure-spend-gap
description: Paid provider calls that fail after send (timeouts) can be billed; check they still hit spend counters and per-shop caps
metadata:
  type: project
---
2026-10-03 T-27-1: image `recordImageGen` recorded 0 cents for failed calls and the shop cap counted only `done` rows, so billed timeouts escaped every cap (S-53).
**Why:** spend controls that only count successes are unbounded while the provider is slow.
**How to apply:** on any paid AI/provider route, check the failure path's cost recording and cap counting; prove with a hanging stubbed fetch (timeout 50 ms) in `security.test.ts` with `it.fails`. Related [[credit-assert-without-reservation]].

2026-10-03 T-27-1 r2: fix pattern verified = ImageGenError.mayBeBilled + cap counts done OR cost_cents>0; residual: 5xx-retry first attempt uncounted (bounded 2x).
