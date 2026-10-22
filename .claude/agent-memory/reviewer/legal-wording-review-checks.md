---
name: legal-wording-review-checks
description: Reviewing legal/privacy wording about PII scrubbing against code
metadata:
  type: feedback
---
Check each claim against PATTERNS in src/ai/pii.ts and the scrub call sites (gateway.ts stripPiiDeep/scrubAssistantRun, providers). Require a "not every form" hedge while S-92 is open; dpa.md can lag with generic "stripped" (T-52-1 B).
