---
name: jobid-dedupe-blocks-retry
description: A guard that re-enqueues a job each pass with a fixed jobId is blocked for 7 days once that job fails (BullMQ keeps failed ids); check removeOnFail or a final-attempt DB write
metadata:
  type: feedback
---

When a pass hands work to a job with a stable jobId and relies on "the next pass retries", check what happens if the job fails all attempts without writing DB state. BullMQ keeps failed jobs for `removeOnFail` age (7 d in `src/lib/queues.ts`), and `addStandardJob-9.lua` returns the existing id as `duplicated`, so re-enqueue is a silent no-op.

**Why:** T-41-2 r1 (2026-10-12): dispatch guard poll (`poll-tracker-<id>-<shipBy>`) with a takeToken timeout left past-ship-by labels with no alert for days. Tests spied `enqueue`, so they could not show it.

**How to apply:** for any `jobId` + "rest next pass" design, list the job's throw paths that write nothing (throttle, adapter factory, DB), and ask for `removeOnFail: true` on that enqueue or a final-attempt write (`isFinalAttempt`). Related: [[review-checks-credits-jobs]].
