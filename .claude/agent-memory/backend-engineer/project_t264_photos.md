---
name: project-t264-photos
description: T-26-4 photos module facts - render charge guard, lock order, enqueuer setter, dev DB has no 2nd shop design, worker returnvalue as dup-job proof
metadata:
  type: project
---
2026-10-02 T-26-4: photos module (`src/modules/photos`) charges once per composition: lock photo_sets row FOR UPDATE, then the composition, charge only when charged_at is null. Lock the set first so two concurrent composition jobs can't both miss finalization (READ COMMITTED counts).

**Why:** concurrent per-composition jobs each saw the other's images still "rendering"; serializing on the set row fixes finalization races.

**How to apply:**
- Job enqueue from a service without a service<->jobs import cycle: `setPhotoEnqueuers` setter registered by jobs.ts (same as ai `setGenerationEnqueuer`); tests override it to capture.
- Dev DB (Desert Bloom seed) has no design with both front and back files and no second shop's design: cross-tenant proof lives in tests; curl uses a random uuid for NOT_FOUND.
- Duplicate-job proof in the real worker: enqueue with an explicit `jobId` override from a /tmp .mts script, then `redis-cli HGET bull:<queue>:<jobId> returnvalue`.
- 2026-10-02 T-26-4 r2 (S-51): createSet subtracts open commitments (uncharged comps with open images); recordRenders takes a per-company pg_advisory_xact_lock BEFORE the set lock and re-checks balance at charge time. Spec helper `spec()` makes a fresh idempotencyKey per call: reuse the object for idempotency tests.
