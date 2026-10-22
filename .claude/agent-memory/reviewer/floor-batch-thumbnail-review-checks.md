---
name: floor-batch-thumbnail-review-checks
description: T-38-3 floor batch-presign review - python replace mutant loop on archive copy, floor build needs VITE_API_URL, rm -rf $VAR blocked
metadata:
  type: feedback
---
2026-10-12 T-38-3: mutate key->URL mapping with a python `replace(a,b,1)` loop on a `git archive` copy (symlinked node_modules, restore with cp from .orig). Include an index-rotation mutant: count-only tests miss it; here only the null-retry test caught it via the cache.
- `pnpm build` in invai-floor fails without `VITE_API_URL` (pre-existing CSP guard); use `VITE_API_URL="" pnpm build`.
- `production/queue` needs `{"station":"pick"|"press"...}`; artwork keys are `artworkPreviewKey`. Presser cookie sign-in works when the seed station token is stale.
- Safety check blocks `rm -rf $P/*`; delete scratch files by literal path or `"${P:?}"/*`.
**Why:** saves setup time on the next floor/files review. **How to apply:** see [[web-polling-review-checks]], [[review-shell-gotchas]].
