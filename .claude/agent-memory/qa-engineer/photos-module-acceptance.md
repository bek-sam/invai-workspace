---
name: photos-module-acceptance
description: Listing-photos web route seam - imaging/ai mock shapes to reuse, and approve-all-passing semantics
metadata:
  type: project
---

Reuse photos.test.ts's imaging vi.spyOn + ai photo-analysis/photo-attach vi.mock shape; web route assumed
`/listing-photos`, verify once T-26-5 lands.

"Approve all passing" (card AC6) only flips images that pass every check to status `approved` (Approved
badge, Approve button removed). Images with a check failure or warning (e.g. Amazon main "Drawn
illustration...", hoodie "design was scaled down...") keep status `rendered` and their own Approve/Reject
buttons on purpose, so a golden-path spec must not assert every `Approve` button disappears after that
click -- assert an Approved badge appears and the Approve button count drops instead (gate failure, wave 26).

The Attach dialog needs a pre-existing AI listing draft for the design (none on a plain fresh seed): create
one via `api.ai.listings.create({ designId, channels: [draftChannel] })` where `draftChannel` is read back
from `photos.getSet(...).images` (the channel of whichever image actually got approved), not hardcoded
etsy/amazon -- `attachToDraft` silently excludes channel-mismatched images (gate run-20261002T235910Z).
