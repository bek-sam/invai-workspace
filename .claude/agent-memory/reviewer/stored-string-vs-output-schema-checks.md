---
name: stored-string-vs-output-schema-checks
description: Values copied from unbounded sources (user display name) into jsonb that a contract output schema caps (.max) poison list endpoints; probe with a 250-char name via router call
metadata:
  type: feedback
---

2026-10-12 T-42-5: `acceptedBy = ctx.user.name` stored uncapped; contract `QaIssue.acceptedBy` is `.max(200)`. User names have no max (Better Auth sign-up/updateUser `z.string()`). The withTenant tx commits before oRPC output validation, so the write persists and every `designs.list` for the shop then 500s ("Output validation failed").

**Why:** 16/16 mutants were killed and tests were green; only a boundary probe found it.
**How to apply:** for any field a handler writes into stored data that an output schema bounds (max, enum, positive), find the source's own bound; if none, probe with `call(router.x, ...)` using an oversize value, then call the list procedure. Pattern lives in [[contract-review-checks]].

2026-10-12 T-42-5 r2: a `.slice(0, N)` cap can cut a surrogate pair; the lone half passes Zod `.max` (counts UTF-16 units) but Postgres jsonb rejects it ("invalid input syntax for type json"), so that write 500s (it rolls back, nothing stored). Probe with `"N".repeat(N-1) + emoji`. Fix: `.toWellFormed()` or cut by code points.
