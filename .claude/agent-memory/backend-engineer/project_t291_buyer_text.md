---
name: t291-buyer-text
description: T-29-1 buyer-text purge gotchas - item artwork keys can be shared design previews, worktree red-proof needs the vitest binary, "still holds X" batch loops need a keyset
metadata:
  type: project
---

2026-10-09 T-29-1: `order_items.artwork_preview_key` of a non-personalized item is the design's own preview (`orders/mapping.ts`, seed), and a manual artwork upload may be shared by items. Delete item artwork objects only under `{company}/artwork/` and only when no other item points at the key (`redactBuyerText` in privacy/service.ts does this).

2026-10-09 T-29-1: red-on-main proof in a `git worktree` with a symlinked `node_modules`: `pnpm vitest` tries to install and fails ("workspace hoist directory is not a real directory"); run `./node_modules/.bin/vitest run ...` instead, and remove the symlink before `git worktree remove --force`.

2026-10-09 T-29-1: a `for(;;)` batch loop that re-selects by a "still holds X" predicate never ends once a row is deliberately left (storage failure kept for the next run); walk by `gt(orders.id, last)` + `orderBy(id)`. Related: [[t283-amazon-retention]].
