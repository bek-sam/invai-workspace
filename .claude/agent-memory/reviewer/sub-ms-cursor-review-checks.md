---
name: sub-ms-cursor-review-checks
description: Microsecond sort/cursor fixes - tests that write rows via real service calls land >1 ms apart, so ms-revert mutants survive; probe with explicit created_at inserts (T-45-1)
metadata:
  type: feedback
---

When a card moves a timeline/cursor from ms to µs precision, check the test actually puts two rows inside one millisecond. Real service calls (transitionItem: lock, update, insert, audit, emit) take >1 ms each, so reverting the cursor `v`, the merge sort or the SQL `before()` compare to ms all stay green.

**Why:** T-45-1 r1 (2026-10-13): three ms-revert mutants survived the shipped paging test; a probe that inserted transitions at .123100/.123200/.123300 went red on each and green at HEAD.

**How to apply:** mutate each µs piece separately in a /tmp worktree; probe with explicit `created_at` inserts (order_item_transitions is append-only: UPDATE is revoked, insert works). Separately: a scratch worktree under the session scratchpad was deleted externally mid full-suite (workers "exited during starting state"); /tmp/review-* worked. Related: [[limit1-without-order-flake]].

r2 (2026-10-13): a /tmp worktree run of backend vitest needs `.env` copied in (global-setup requires DATABASE_URL), else every mutant looks "red" for the wrong reason; check the failing test name, not just the exit code.
