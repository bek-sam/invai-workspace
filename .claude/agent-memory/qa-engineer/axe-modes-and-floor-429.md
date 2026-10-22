---
name: axe-modes-and-floor-429
description: axe baseline keys are path-dependent; floor a11y flakes on back-to-back runs from floor/login 429
metadata:
  type: project
---
2026-10-10 T-34-5: floor axe targets vary run to run (row numbers, state classes), so the floor spec keys on the last compound selector; web targets were stable. Back-to-back floor a11y runs hit a 429 on floor/login (shared bucket) and fail at "Choose a station": wait ~1 min between runs, read the trace network before blaming the UI. Stack children re-parent: stop dev:all by listing its listeners and their parents, not just pgrep -P.
