---
name: limit1-without-order-flake
description: Flaky test triage - a .limit(1) select without orderBy over a fixture set that mixes counted and uncounted rows picks an arbitrary row in the shared invai_test heap
metadata:
  type: feedback
---

When a scoped suite is intermittently red on a count assertion, grep the failing test for `.limit(1)` without `orderBy` that picks "one" row to mutate. If the fixture set mixes counted and not-counted rows, the pick is heap-order dependent (shared `invai_test`, free space from earlier files), so the test flakes.

**Why:** T-41-2 r2 (2026-10-12): dispatch.test "a scan lands" picked a labeled shipment with a future ship-by 1 in 6 runs, so the count stayed 6 instead of 5. The author put it down to load.

**How to apply:** prove it deterministically in a git-archive copy by forcing the bad pick (probe red with the same message). Then run the base a few times to separate it from pre-existing flakes (the batchBuy concurrent timeout predates wave 41). Related: [[jobid-dedupe-blocks-retry]].
