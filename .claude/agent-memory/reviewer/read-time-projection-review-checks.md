---
name: read-time-projection-review-checks
description: Reviewing a read-time recompute (e.g. AI-use notice on drafts) across get/list/approve/export; batched-lookup mutant, live run hygiene (T-48-4)
metadata:
  type: feedback
---
For a value recomputed at read time over several paths, mutate each path separately (get, batched list, approve, export, persist) and add a "list maps every row to the first row's key" mutant: filtered single-design list tests let it survive (T-48-4 d3).

**Why:** batched `Map` lookups in list mappers are only exercised by multi-entity lists; per-entity tests stay green.

**How to apply:** look for `mapX(tx, rows)` + `uses.get(r.fk)`; if every list test filters by one fk, note the gap.

Live-run hygiene: a live worker on a test Valkey DB (e.g. 6) leaves ~900 BullMQ keys; `valkey-cli flushdb` is refused by the permission classifier, so pick a DB and report leftovers instead. Each direct vitest run in a worktree left a `test-redis-db-lock:N` (DB 15, ~2 h TTL, dead pid): run mutants in as few vitest invocations as possible. Backend `.env` may hold a non-empty OpenAI key; `aiKeysLocked` (env.ts) keeps the mock, still set the key vars empty for live runs.
