---
name: typecheck-after-test-edits
description: Run pnpm typecheck after editing tests; vitest does not typecheck
metadata:
  type: feedback
---
Run `pnpm typecheck`, not only vitest, after editing tests.

**Why:** T-29-4 round 2 left a `X | null` passed where non-null was expected (TS2322); vitest passed, gate typecheck failed.
**How to apply:** before committing any test change, run typecheck and narrow nullable fixtures with a guard.
