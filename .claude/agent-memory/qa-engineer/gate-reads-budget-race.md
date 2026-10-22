---
name: gate-reads-budget-race
description: Gate floor-suite 429s come from the shared per-company reads bucket drained by web+floor test traffic; how to measure it with Valkey MONITOR
metadata:
  type: project
---
2026-10-11 wave 36: the floor suite after the web suite hit `reads` 429 (300 burst, 5/s refill) on Desert Bloom. Web ~4.5/s for 3 min, floor ~8.5/s (each a11y Pick screen = ~27 files.downloadUrl). Pass or fail depends on run speed, not on a code change.
**Why:** a faster run gets less refill. Proposed fix: gate clears tb:* before each suite (platform-sre) and a batch thumbnail presign (floor/architect).
**How to apply:** measure, don't guess. Run `valkey-cli MONITOR`, keep only top-level lines (drop `[0 lua]` lines, or each EVAL counts 4 times), then replay the bucket per key. Playwright traces include leaked contexts' network, which is how to spot pages a spec never closed. See [[floor-rate-limit-429-as-offline]], [[axe-modes-and-floor-429]].
