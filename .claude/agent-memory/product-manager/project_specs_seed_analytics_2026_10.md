---
name: specs-seed-analytics-t53-5
description: T-53-5 specs for B-34 scale seed profiles and B-49 analytics queries; status and the one missing definition
metadata:
  type: project
---

2026-10-14 T-53-5: `specs/seed-scale-profiles.md` is ready; `specs/analytics-first-queries.md` is blocked: definitions, only `overdue_open` is missing (late_rate, film_waste_cost, reprint_cost, contribution_margin exist).
**Why:** README of metrics/definitions lists overdue_open, scan_block_rate etc. as "still to define"; film use and reprint rate live inside other definition files.
**How to apply:** when the data-analyst adds overdue_open, flip the analytics spec to ready. Profile counts are proposals (confidence 2, no pilot data); replace with real shop numbers once a pilot exists.
