---
name: wave27-t27-3-review
description: T-27-3 photos_lifestyle migration co-review (round 1, approve) — no-FK-across-module pattern, index swap on a small new table
metadata:
  type: project
---

2026-10-03 T-27-3 (co-review, approve): `photo_pushes.connectionId`/`listingId` intentionally carry
no FK at all, not even single-column — a documented cross-module boundary choice (photos doesn't
reach into `channels`' schema; the service re-reads both rows under `withTenant` before use). Idempotency
on `photo_pushes` is the right shape: unique `(company_id, idempotency_key)` plus a stored `request_hash`
that turns a changed-params retry into `CONFLICT` instead of a silent second push.

**Why:** worth remembering as the reference example next time a module needs a "tolerated foreign-table
read" of another module's tables without an FK (card's own words, `src/db/schema/photos.ts` doc comment).

**How to apply:** when co-reviewing a migration with a cross-module reference and no FK, check for (a) an
inline doc comment naming the reason, and (b) the service re-validating the referenced row under the tenant
before use, before treating the missing FK as a gap.
