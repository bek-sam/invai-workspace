---
name: k6-threshold-env-optin
description: k6 thresholds that only exist when an env var is set; check the run's THRESHOLDS block, not the script (T-57-3)
metadata:
  type: feedback
---
2026-10-14 T-57-3: the AC said the `reads_429` threshold is "set in phase 2". The script only added it when `READS_429_MAX` was set, and the phase-2 run never set it. The `.txt` THRESHOLDS block has no line for it, and a Counter with no samples is missing from the summary JSON entirely.
**Why:** an opt-in threshold passes a regression silently.
**How to apply:** grep the saved `*.txt` THRESHOLDS block for every AC threshold. Find model numbers with a node `--input-type=module` probe on the pure model file, using the same seed. See [[k6-threshold-review-checks]].
