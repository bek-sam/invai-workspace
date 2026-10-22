---
name: shopify-client-mutation-retry
description: Shopify shopifyGraphql retries 5xx inside the client; any non-@idempotent mutation (productUpdate media) duplicates on 502-after-apply (S-52)
metadata:
  type: project
---
2026-10-03 T-27-4: `shopifyGraphql` (channels/shopify/client.ts) re-sends on 5xx with no read-back. Safe for `@idempotent` mutations (inventorySetQuantities), not for productUpdate media or any new mutation.
**Why:** a gateway 502/504 can come after Shopify applied the write; card-level read-back dedupe never runs.
**How to apply:** on every new Shopify (or other channel client) mutation, check whether the client loop retries 5xx; prove with a fetch stub that stores then answers 502 (see shopify/security.test.ts).
