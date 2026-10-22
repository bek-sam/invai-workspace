---
name: property-and-axe-review-checks
description: How to review property tests (fast-check/hypothesis) and axe a11y specs without E2E: generator probe, worktree mutants, node probe of baseline logic
metadata:
  type: feedback
---

2026-10-10 T-32-3: property/axe test cards.
- Vacuity: copy the test's strategy into a scratch pytest in the worktree and count outcomes (ok vs NestError, multi-sheet, rotation) before trusting "passes".
- Mutants: python replace-once helper on a worktree copy, restore from a .orig copy; avoid `|`-delimited pair lists when the code contains `||`.
- A surviving mutant may be near-equivalent (water-fill remainder guard: capped sizes have frac 0); explain rather than block.
- Baseline shrink-only logic is pure: run `node probe.ts` (Node 24 strips types) on the committed a11y-core.ts beside the baseline, with node_modules symlinked.
- `pnpm typecheck` in a worktree with symlinked node_modules tries to install (pnpm 12); use `./node_modules/.bin/tsc --noEmit` and `biome check .` directly.
**Why:** E2E was held by another card; these gave real evidence without the stack.
**How to apply:** any test-only card adding property or axe specs. See [[test-only-commit-review-checks]].
