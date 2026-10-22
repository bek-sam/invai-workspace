---
name: web-test-collection-checks
description: invai-web Vitest include is src/**/*.test.ts only; new .test.tsx files are silently never run, so compare file/test counts before vs after
metadata:
  type: project
---

2026-10-10 T-31-2: invai-web `vite.config.ts` test include is `["src/**/*.test.ts"]`. A new `*.test.tsx` is never collected; `pnpm test` stays green with the same count (181) and the author reported it as passing.

**Why:** caught only because the git-archive mutation run printed "No test files found".
**How to apply:** for any web/floor card adding tests, grep the `pnpm vitest run --reporter=verbose` output for the new test names and compare file/test counts with the parent commit. For the mutation proof, widen the include in the scratch copy only.
