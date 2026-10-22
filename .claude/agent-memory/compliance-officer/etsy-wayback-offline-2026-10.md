---
name: etsy-wayback-offline-2026-10
description: On 2026-10-13 etsy.com returned 403 to all fetches and Wayback was offline/empty, so B-412 claims stayed unverified
metadata:
  type: project
---
Etsy legal/help pages 403 (curl and WebFetch); web.archive.org blocked in WebFetch, CDX 429, captures "Temporarily Offline"; availability API empty. B-412 open.
**How to apply:** retry Wayback via curl (not WebFetch) at the next watch; ask owner to paste page text if still blocked.
Also: file retention is 30 + 7 days (sst.config.ts:178-204, jobs.ts:200); see [[privacy-retention-code-built]].
