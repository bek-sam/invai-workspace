---
name: project-t26-1-photos-contract-review
description: T-26-1 photos contract co-review findings relevant to building T-26-5/T-27-5 listing-photos screens
metadata:
  type: project
---

2026-10-02 T-26-1 r1 (co-review, approved): the `photos` contract (`invai-contracts` 0.12.0) gives
T-26-5/T-27-5 everything needed without guessing — `DesignPhotoAnalysisResult` discriminated union
for pending/ready polling (reuse the existing `production.jobs.get`/`JobRef` poll pattern, no new
one needed), `PhotoEstimate.canAfford`/`skipped` precomputed, `PhotoImageCounts` for progress,
closed `PHOTO_CHECK_CODES`+`severity`+pre-formatted `detail` string for plain-sentence mapping,
`PhotoPush.skipped[{reason: "already_pushed"}]` for the second-push-shows-already-there case, and
`photo_set.updated` realtime event. `creditKind.photo_image`/`photo_scene` i18n keys (billing.tsx
uses a template-key lookup with fallback, not a `Record`, so nothing breaks until T-26-5 adds them)
and the `keysForEvent` case are explicitly named as T-26-5's job in ADR 0023's "Follow-ups".
