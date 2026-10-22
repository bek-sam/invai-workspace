---
name: outbound-adapter-dedupe-checks
description: Reviewing marketplace adapter read-back dedupe (Shopify media push etc.): check the matching field is unique per item in the real caller's data, not just in the author's fixtures
metadata:
  type: feedback
---

When an adapter dedupes a retry by reading back and matching on a field (alt text, title, note), trace what the real caller writes into that field before trusting the tests.

**Why:** 2026-10-03 T-27-4: Shopify image push matched processing media by exact alt; tests used distinct alts per image, but `photos/service.ts` gives every image of a set the same per-channel alt, so a second push during processing was skipped entirely. A 20-line probe vitest file in a `git archive` copy proved it.

**How to apply:** grep the producer of each matched field (`altText`, `filename`) in the calling module; if it is shared across items, the match is not one-to-one and the finding is blocking. Run checks on `git archive <sha>` with symlinked node_modules and direct `./node_modules/.bin/{tsc,biome,vitest}` (pnpm refuses a symlinked node_modules) when the working tree holds another card's uncommitted work. For round 2, re-run the same probe against the fix commit plus a "legacy data" case (rows written by the pre-fix code must not be mis-claimed); T-27-4 r2 passed all three.
