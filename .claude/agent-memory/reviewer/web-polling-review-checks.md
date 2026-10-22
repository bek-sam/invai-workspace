---
name: web-polling-review-checks
description: Web screen review checks for polled/presigned data — side-effect POSTs used as queries, re-signed URLs per poll, count-keyed triggers
metadata:
  type: feedback
---

2026-10-02 T-26-5: when a web screen polls, read the backend handler of the polled procedure. A POST "get-or-enqueue" (photos.analyzeDesign) that re-enqueues on a failed row turns a `pending`-only poll stop rule into an endless paid loop.
2026-10-02 T-26-5: presignGet makes a new URL on every call (new X-Amz-Date), so polling a procedure that returns signed URLs re-downloads every `<img>` each poll; also check list grids use the `useInView` lazy SignedImage pattern (designs.index.tsx, B-209).
2026-10-02 T-26-5: auto-trigger effects keyed on a COUNT (approved count → exportZip) miss swap cases; ask for id-set keys. Reviewer cannot write scratch files outside reviews/ (guard-paths); use `node --input-type=module -e` for ad-hoc scripts.

**Why:** these were all missed by the author's report despite green checks and screenshots.
**How to apply:** on any web card with refetchInterval, realtime invalidation or signed images.
2026-10-02 T-26-5 r2: when a fix wraps errors into a custom ErrorState code, check it doesn't drop FORBIDDEN/NETWORK handling (title, no-retry) that states.tsx keys on code.
