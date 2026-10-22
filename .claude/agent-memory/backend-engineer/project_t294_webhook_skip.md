---
name: project_t294_webhook_skip
description: T-29-4 gotchas for red-on-main proof in a worktree and live webhook exercise
metadata:
  type: project
---
Red-on-main in a temp worktree: symlink invai-backend/node_modules, copy `.env`, run `node_modules/.bin/vitest` (pnpm refuses the symlinked hoist dir). Live webhook: sign with `signShopifyBody` via a .mts script, POST /webhooks/shopify, needs worker running (webhooks are enqueued). Capture a connection's `settings` jsonb before PATCHing it, the dev row only held {"autoImport":true}.
