---
name: shopify-media-push
description: Shopify product image push facts (2026-07) - productUpdate media, no @idempotent, filename from URL, image null until READY; guard hook trips on heredoc reports
metadata:
  type: project
---

2026-10-03 T-27-4: Shopify `productUpdate(product, media:[CreateMediaInput])` needs only `write_products`. It has no `@idempotent` directive, and CreateMediaInput has no filename (Shopify takes it from the URL's last segment, maybe adding `_<uuid>`). `MediaImage.image` is null until READY, so the read-back dedupe matches by CDN filename stem, or by a per-image alt marker `[img <8 hex>]` while processing (r2 fix: photo sets share one alt, so a plain-alt match mapped many images to one media; every match must be one-to-one). `fileCreate` has `filename` but needs `write_files`. Mock connections store `scopes: []`, so treat an empty list as unknown.

**Why:** the next card that touches Shopify media or scopes needs these facts without re-reading the docs.
**How to apply:** python heredocs are blocked too ("script doesn't exist"); use Edit. Write reports with the Write tool, not a bash heredoc: guard-bash.py blocked a heredoc whose report text started a line with "No ...".

2026-10-03 T-27-4 follow-up: `validateProductImages`'s https-only check also blocked the MOCK adapter against local MinIO presigned URLs (`http://localhost:9000/...`), breaking the mock push in dev/gate/E2E. Fixed with an opt-in `{ allowLocalHttp: true }` param that mock.ts passes and live.ts doesn't, narrowed to `localhost`/`127.0.0.1` hosts (not "any http outside production") since the mock also runs under CI/demo envs. **How to apply:** when a shared validator in a mock+live pair needs to loosen a rule for the mock only, add an explicit opt-in param at the validator, not an env check inside it — keeps live's behavior independent of our own env.
