---
name: wave55-plan-review
description: Wave 55 plan review r1 - changes-required P1-P3; overdue_open product calls (on-hold counts, partly shipped counts, instant compare)
metadata:
  type: project
---
2026-10-14: wave 55 plan review r1 changes-required. overdue_open: on-hold counts with split column, partially_shipped counts (order grain), ship_by is timestamptz so UTC vs shop tz only affects date buckets; query needs injectable now for boundary test. T-55-3 card lacked a stated question.
**How to apply:** check the data-analyst definition follows these before approving the spec's query 2 status.
