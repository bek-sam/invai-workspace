---
name: project-listing-photos
description: AI listing photos (SCR-008, scope item 18, decision 0022) — status and the SCR-007 distinction
metadata:
  type: project
---

Owner approved "AI listing photos" in chat 2026-10-02, quote "implement these all": wave 26 (phase A, template photo sets) and wave 27 (phase B, generated lifestyle scenes + Shopify push). Tech lead wrote cards first (`waves/26`, `waves/27`); PM then filed `product/scope-changes/SCR-008-listing-photos.md`, scope item 18 (`product/scope.md#listing-photos`), `decisions/0022-listing-photos-design-lock.md`, `specs/listing-photos.md`, and plan review `waves/26/reviews/plan-product-manager-r1.md` (verdict: approve).

**Why:** this is explicitly NOT SCR-007 (`scope-changes/SCR-007-original-design-pipeline.md`, still open/undecided under `owner-inbox.md` OI-17) — SCR-007 is an image model inventing new designs from a niche brief; SCR-008 only photographs a design the shop already uploaded. Decision 0006's "AI design generation" cut is untouched by SCR-008. The hard rule (decision 0022): the design's own pixels are only ever composited by invai-imaging, deterministically — never drawn or edited by any image model, in either phase.

**How to apply:** if asked about AI design generation going forward, check whether it's "photographing an existing design" (in scope, SCR-008/item 18) vs "inventing new artwork" (SCR-007, still needs an owner decision via OI-17 — don't conflate the two). Real OpenAI image generation stays off by default (`IMAGE_GEN_PROVIDER` unset); OI-25 is open for the owner to turn it on — check its status before assuming phase B AI calls are live. Credit prices (1 template / 10 scene) are explicitly starting values the owner may change.
