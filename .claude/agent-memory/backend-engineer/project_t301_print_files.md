---
name: t301-print-files
description: T-30-1 orphan-sweep testing and scratch-exercise gotchas - MinIO can't backdate objects, use a separate bucket for sweeps, QueueEvents fails from scratch tsx, mutation-check cross-tenant filters
metadata:
  type: project
---

2026-10-09 T-30-1: MinIO objects can't be backdated, so age-based sweeps are tested by passing `now` = now + min age + 1 day (`purgePiiObjects(later, [companyId])`); keep `only` so other tests' companies aren't swept.

2026-10-09 T-30-1: any scratch exercise of a prefix sweep (orphan renders) must use its own `S3_BUCKET` (e.g. `invai-t30-1`): seed company ids/paths share the `invai-local` bucket with the dev DB, and a scratch DB that doesn't reference them would delete dev objects. Clean with `deletePrefix(\`${companyId}/\`)` afterwards.

2026-10-09 T-30-1: BullMQ `QueueEvents` from a scratch `.mts` throws "could not load the optional 'ioredis'"; poll `queues.reports.getJob(id)` + `isCompleted()`/`returnvalue` instead. Valkey DB 12 held stale keys from older runs; flush before starting a worker on it.

2026-10-09 T-30-1: a cross-tenant "find companies first, then per-company filter" job hides a missing per-company filter in tests unless the same company also has a due row; mutation-check it (my K mutation passed until the test added a due sheet). Related: [[t291-buyer-text]].
