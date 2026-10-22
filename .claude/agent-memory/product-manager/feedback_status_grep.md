---
name: status-format-grep
description: Backlog open-row sweeps must match every status format that mentions P1/P2, not just "open (P"
metadata:
  type: feedback
---

When sweeping `waves/backlog.md` for open P1/P2 rows, test the status cell (last column) for `P[12]` and exclude `done`, instead of grepping `open \(P[12]`.

**Why:** T-50-5 round 1 missed B-382 (`proposed (P2, verify first)`); reviewer blocked.

**How to apply:** `awk -F'|' '{s=$(NF-1); if (s ~ /P[12]/ && s !~ /^ *done/) print}'`, then list the formats found in the report.
