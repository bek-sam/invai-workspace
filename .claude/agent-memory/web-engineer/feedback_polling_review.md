---
name: feedback-polling-review
description: Round-2 review patterns worth checking proactively on any polling/retry screen
metadata:
  type: feedback
---

When building a screen that polls a backend job (analyzeDesign, zip export, any `status: pending`
loop), check two things before calling it done, since reviewers (reviewer + product-designer) both
caught these on T-26-5 round 1:
1. Does the poll ever actually stop on permanent failure? If the backend silently re-enqueues and
   keeps answering `pending` on failure, track the last seen `jobId`/key and stop polling + show a
   translated failed state with Retry when it changes underneath you, instead of trusting a
   `status === "failed"` branch that may be unreachable.
2. Is a re-fetched derived resource (zip, export, bundle) keyed on a stable identity (sorted id
   set) rather than a count or boolean? A count-based trigger misses "approve one, reject another"
   and can serve a stale download link.

**Why:** both caused real failing scenarios in review (infinite spinner, stale download) that
typecheck/lint/tests didn't catch — only live exercise + reviewer scenario-walking found them.
**How to apply:** build-dashboard-screen cards with any job polling or derived-artifact rebuild.
