---
name: tracking-is-webhook-first
description: Carrier tracking is webhook-first with only a daily 3+ day fallback poll and one platform EasyPost account; any "tracker health / last poll" design must account for it
metadata:
  type: project
---

Carrier tracking in invai-backend is webhook-first (EasyPost `tracker.updated`). The only poll is a daily 06:20 UTC sweep of shipments still `labeled` 3+ days after the label (`shipping/jobs.ts` TRACKER_POLL_AFTER_MS). EasyPost is one platform account (`integrations/carriers/index.ts` carrierTracking), not per shop.

**Why:** T-40-4 (2026-10-12) spec defined tracker outage as "last poll failed or older than 2 h", which would be true almost always and pause the dispatch guard for good. Ruling R1 in `waves/40/reviews/T-40-4-architect-r1.md`: health is stored per shipment (`trackerCheckedAt` / `trackerCheckFailedAt`), the guard polls once a shipment passes its pickup deadline, and it warns only after a successful check.

**How to apply:** when a spec or card relies on "freshness" of tracker data, check it against the webhook-first and daily-poll facts. Also remember `today/service.ts` `resolveStale` resolves every open alert of the listed kinds whose key was not raised this pass, so "keep it open while paused" means adding the key to `keep`.
