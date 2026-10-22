---
name: t-26-2-amazon-etsy-findings
description: Confirmed 2026-10-02 marketplace image facts — Amazon apparel on-model main-image rule, Etsy's 20-photo limit is current
metadata:
  type: reference
---

From the T-26-2 (imaging garment templates) compliance review, 2026-10-02:

- **Amazon apparel main image must be on-model** (standing, no sitting/kneeling; no
  mannequin/dress form) for women's and men's clothing, in addition to the long-standing
  "no illustration/drawing/mockup, must be a photograph" rule. InvAI's drawn templates are
  all illustrations today, so `illustration_not_photo` already blocks every view from
  passing `amazon_main` — but once phase B (wave 27) produces real/AI-rendered
  non-illustration images, the `amazon_main` check also needs an on-model check for
  apparel, or a flat real photo would wrongly pass. Flagged as a wave-27 follow-up, not
  blocking for T-26-2.
- **Etsy raised its per-listing photo limit from 10 to 20 in August 2025.** "Up to 20
  images" in `specs/listing-photos.md` is current, not stale — many SEO blogs still say
  "10," so don't trust a single source on this one.

**Why this matters:** both facts will recur in future listing-photo or Etsy-packet work
(wave 27 phase B, `listing-compliance-check` runs). Re-verify against official pages once
they become reachable (see [[marketplace-pages-unreachable]]) rather than assuming these
stay current forever — Amazon/Etsy image policy moves roughly yearly.
