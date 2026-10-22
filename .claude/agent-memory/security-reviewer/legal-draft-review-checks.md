---
name: legal-draft-review-checks
description: Recurring overclaims to check when reviewing InvAI legal drafts (privacy/DPA/terms) against code
metadata:
  type: project
---

2026-10-13 T-48-1: when reviewing legal retention text, check that the old-version caveat (bucket versioning, noncurrent 7 days, S-78/S-87) covers every object kind (art, photos, print files, zips), not only raw/CSV/label; the lifecycle rule is bucket-wide and no delete removes versions.
Also check that each cite supports its own claim, not just that the line exists (shopify `common.ts` topics list was cited for "signature-verified"; the HMAC check is `verifyShopifyHmac`).
2026-10-13 T-49-2 B: for an access claim ("services are refused X"), check every principal holding the bucket (all task roles, presign signer, any CDN origin), not just the deny list; and that the claim is conditional on deploy while config is not live.
Use `git show HEAD:<path> | awk` for line numbers; `nl` skips blank lines and gives wrong numbers.

**Why:** legal drafts go to counsel and marketplace reviewers; a claim stronger than the code is a PII promise we break.
**How to apply:** every legal or questionnaire review. Related: [[amazon-dpp-evidence-pack]]
2026-10-13 T-51-3: run the AI scrubber itself on sample text (`node --import tsx -e` on `src/ai/pii.ts` `stripPii`) before accepting a "X is stripped" claim: `[zip]` matches ZIP+4 only, and names are never stripped.
