---
name: project-t273-lifestyle-push
description: T-27-3 photos phase B facts - mock Shopify needs https URLs (local MinIO is http), imaging /photo/zip refuses non-images, guard hook blocks python heredoc scripts
metadata:
  type: project
---
2026-10-03 T-27-3: scene jobs (`photos/scenes.ts`), push (`push.ts`), zip README appended in the backend (`zip-readme.ts`).

**Why:** non-obvious environment and integration facts that cost time.

**How to apply:**
- The Shopify `pushProductImages` mock validates `https:` URLs, but local presigns are `http://localhost:9000`. To exercise a push on dev, start the worker with `S3_PUBLIC_ENDPOINT=https://localhost:9000` (the mock never fetches). Reported to integrations-engineer.
- Imaging `/photo/zip` accepts only .jpg/.jpeg/.png keys (S-50). Text files (README) have to be appended to the finished zip by the backend.
- The guard hook blocks `python3 - <<EOF` scripts ("script doesn't exist yet"). Use the Edit tool, or write a file first and run it in the next call. In zsh, `set -- $var` doesn't word-split.
- Real imaging flags the mock's IMAGE_GEN_MOCK_DRIFT stripes as `region_changed`, not `design_drift`.
