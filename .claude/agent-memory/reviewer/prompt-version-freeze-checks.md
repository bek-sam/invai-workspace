---
name: prompt-version-freeze-checks
description: How to verify a prompt-version bump keeps the old text byte-identical (digest probe on parent, wide sweep, branch mutants) — T-40-3
metadata:
  type: feedback
---

For a prompt vN+1 that must leave vN text byte-identical for some inputs (T-40-3 scene prompt v5):
recompute the test's pinned sha256 with a tsx probe in a parent `git archive` (proves the freeze is
real old output, not captured from new code), then run a wider sweep (other hexes, analyses, garments)
through both parent and head and compare digests. Mutate the selector (threshold, invalid-input
handling, ref choice, extra sentence) in a head archive; each should turn a test red.

**Why:** a freeze test whose digest was captured after the change proves nothing; a narrow freeze
set can miss inputs that changed.
**How to apply:** any card that bumps a prompt/template version but promises old outputs unchanged.
Also check where the ref is stored (ai_jobs via caps.ts) and printed (runner header) — see [[review-checks-ai-provider]].
