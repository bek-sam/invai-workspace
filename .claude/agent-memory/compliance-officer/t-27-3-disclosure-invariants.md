---
name: t-27-3-disclosure-invariants
description: T-27-3 photos review — structural invariants that keep disclosures correct, and one real gap in the zip README
metadata:
  type: project
---

Reviewed and approved 2026-10-03 (`invai-docs/waves/27/reviews/T-27-3-compliance-officer-r1.md`).

- XMP `contains-synthetic-performer` is decided once at `createSet` from the scene kind/analysis
  (`sceneContainsPerson`), and the provider's `containsPerson` field is a passthrough of that same
  request flag (both mock.ts and openai.ts), never inspected from pixels — matches ADR 0023 §3.
  Re-check this invariant if a future card lets the provider report its own person detection.
- Lifestyle images can never land on `amazon_main`: `plan()` (`invai-backend/src/modules/photos/service.ts`)
  refuses a set with zero template compositions, so slot 0 is always a template and
  `presetFor(channel, 0)` only maps to `amazon_main`. This is structural, not a runtime check — worth
  re-verifying if templates ever become optional.
- Etsy disclosure (`imageDisclosures.aiGenerated`/`syntheticPerformer`) OR-merges monotonically in
  `attachPhotosToDraft` and is never cleared by a later template-only attach.
- Real gap (non-blocking): `zip-readme.ts`'s `readmeText()` is channel-agnostic — the Etsy-specific
  "mark the listing as made with AI" line appears verbatim inside Amazon/TikTok/Walmart's
  `README.txt` too. Not false, just irrelevant there. Flag again if a future card touches this file.
- Carried-forward gap from [[t-26-2-amazon-etsy-findings]]: Amazon's on-model apparel main-image
  check is still missing in imaging (T-27-2's territory). This card's slot ordering keeps it from
  biting today, but it needs closing before a real shop's non-template `amazon_main` image ships.
