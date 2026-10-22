---
name: wave26-photos-coreview
description: Co-review notes from T-26-1/T-26-3/T-26-4 (listing photos pipeline, ADR 0023) — partial-unique-index on a growing ledger, run-twice charge proof pattern
metadata:
  type: feedback
---

- 2026-10-02 T-26-3 (migration co-review, approve): a partial unique index added to an
  *existing*, write-heavy, unbounded-growth table (`ai_credit_ledger`, not brand-new) via plain
  `CREATE INDEX` (no `CONCURRENTLY`, no `SET LOCAL lock_timeout`) is fine while the table is still
  small/pre-pilot (checked actual row count: 28 locally), but is the same risk class as
  `audit_log`/`inventory_movements` once a pilot brings real volume — flag as a non-blocking
  follow-up, not a hard block, and check the table's *actual* row count before deciding severity
  rather than going on name alone.
- 2026-10-02 T-26-4 (new-tables co-review, approve): the strongest evidence for a
  charge-once-per-unit guard (`SELECT...FOR UPDATE` + `charged_at IS NULL`) is a test that runs
  the job inline **twice** over every unit and asserts the ledger row count equals the unit count,
  not a unit test of the guard condition alone — `photos.test.ts` "a rerun charges nothing" is the
  pattern to look for on every future idempotent-job co-review.
- 2026-10-02: when a card's grant-file list is long (schema index export, router mount, jobs
  import, bucketFor + its test), `git show --stat <commit>` plus reading each hunk is fast enough
  to confirm "touched only the granted line" — worth doing even under token budget since it's the
  cheapest way to catch scope creep in a shared file.
