---
name: t412-dispatch-guard
description: T-41-2 dispatch guard gotchas - generateAlerts returns toPoll, tests need createLocation, zone.test column allowlist, red-on-base via temp worktree.
metadata:
  type: project
---

generateAlerts (today/service) now returns `toPoll`; today/jobs enqueues pollTrackerJob after the tx (shipping/jobs imports today/service, so the reverse import would cycle).
**Why:** A2 cycle ruling. **How to apply:** any new cross-module enqueue from the alert pass goes through the job wrapper, not the service.

- Any test calling `summary` or `generateAlerts` needs `createLocation(companyId)` (lowStock throws "Create a location first").
- Adding a column to `shipments` breaks `shipping/zone.test.ts` SHIPMENT_COLUMNS allowlist; update it (owned) and keep the PII-name regex guard.
- 1,000 orders in a test also trips the plan-limit alert (created = 201, not 200).
- Red-on-base: `git worktree add -f /tmp/.../base <sha>`, symlink node_modules, copy .env, run `node_modules/.bin/vitest`, then `git worktree remove --force`.
