---
name: t311-photo-keys
description: T-31-1 (S-60) photo-slot key checks live in renderValues; dev DB seed has no photo-slot template; exercising imaging needs your own uvicorn port
metadata:
  type: project
---

2026-10-10 T-31-1: `renderValues` in personalization/service.ts is the single choke point to imaging; it takes the company from the first segment of `outKey` (fail closed if not a UUID) and drops and flags any photo value that isn't `isCompanyKey`. Any new render path must go through it, not call `imaging.renderPersonalization` directly.

2026-10-10 T-31-1: the seed's templates are text-only, so to curl a photo-slot path on the dev DB you have to create a temporary template (note it in the report, then delete it). Run your own imaging (`uv run uvicorn app.main:app --port 81xx` in invai-imaging) and start the API with `IMAGING_URL=http://localhost:81xx`. Template slots need `maxChars` as a number (the API rejects null). Related: [[t264-photos]].
