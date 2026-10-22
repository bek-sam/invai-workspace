---
name: audit-free-text-review-checks
description: Reviewing "free text out of append-only rows" cards (T-52-4) - migration regen-from-base proof, python mutant loop, router-level role probe, worktree pnpm/uv gotchas
metadata:
  type: feedback
---
2026-10-13 T-52-4: (1) Prove a migration was not hand-edited by restoring the base `_journal.json` (git show <base>:...), deleting the new sql+snapshot in the worktree, running `drizzle-kit generate --name <same>` and diffing the SQL (identical = good). (2) A python loop (exact-string replace, assert count==1, copy .orig, restore in finally) ran 10 mutants over 3 test files in ~5 min. (3) A "refused role" claim backed only by ROLE_PERMISSIONS can be proven with a throwaway worktree test calling `call(router.x.y, input, {context})` with `permissions: new Set(ROLE_PERMISSIONS.<role>)` (setItemFlag lives at `router.orderItems.setFlag`, perm orders.map). (4) In a symlinked-node_modules worktree `pnpm typecheck/lint` fail ("hoist directory is not a real directory"): call `./node_modules/.bin/tsc` and `biome` directly. Full suite in /tmp worktree: imaging/contract.test.ts fails `uv ENOENT` (env-only); took 552 s.
**How to apply:** any card moving PII out of audit/transition rows or adding a tenant table. See [[migration-and-shared-repo-review-checks]], [[worktree-env-by-name]].
