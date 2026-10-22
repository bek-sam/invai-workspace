---
name: tracker-poll-budget
description: EasyPost tracker polls share one global 5/s token bucket; dispatch re-polls are capped at 10 per shop per pass for that reason (wave 47 A1)
metadata:
  type: project
---
2026-10-13 wave 47 A1: `easypost:trackers` is one global bucket (5/s, takeToken throws after 120 s, shipping/jobs.ts ~500); ship queue concurrency 5. Dispatch re-polls: 6 h interval, stop 3 days after ship-by, max 10 per shop per pass inside the 50 cap; jobId `poll-tracker-<id>-recheck-<checkIso>`.
**Why:** 50 re-polls/shop would saturate the bucket at about 30 busy shops, and throttled polls flip alerts to "unconfirmed".
**How to apply:** any new poller on the ship queue must budget against this bucket. The DB check time is the guard; a BullMQ jobId only filters (dedupes while the hash exists). Related: [[tracking-is-webhook-first]]
