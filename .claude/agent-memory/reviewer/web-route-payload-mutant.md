---
name: web-route-payload-mutant
description: Web cards that save "only {id, field}" from a route file usually have no test of the request body; mutate the mutate() payload and check e2e
metadata:
  type: feedback
---
2026-10-13 T-48-5: unit tests covered the extracted component only; the route's `mutate({ id, aiUse })` could send the whole form (`...payload()`) with 271/271 and e2e still green.
**Why:** route files (designs.$designId.tsx etc.) have no unit tests; e2e checks toasts and reloads, not request bodies.
**How to apply:** for any "sends only X" AC, run the whole-payload mutant; the fix is an e2e `page.waitForRequest("/rpc/<proc>")` asserting input keys. Worktree recipe: archive web into /tmp/<dir>/invai-web and symlink invai-ui and invai-contracts beside it (links are ../../../invai-ui, tests may require ../invai-ui/node_modules).
2026-10-13 T-48-5 r2: author moved calls into helpers and unit-tested them; the route-bypass mutant still passed every unit test (276/276) and was caught only by the e2e body check. Approved: gate.sh runs all web e2e before the push stamp. Always re-run the mutant in the route, not in the helper.
