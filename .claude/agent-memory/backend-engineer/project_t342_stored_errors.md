---
name: t342-stored-errors
description: T-34-2 gotchas for scrubbed-error tests and worktree red proofs
metadata:
  type: project
---
Driver-shaped test error: `new Error("Failed query: ...\nparams: <value>")`; assert stored column matches /^Failed query/ and lacks the value. voidShipment/buyLabel wrap carrier errors in fixed text, so raw text reaches shipping/jobs alertStuck only from a DB-side failure (mock `outbox.emit` for one event name, passthrough otherwise; preset the redis failure counter to reach "alerted" in one run). Red proof: git worktree + node_modules symlink + .env copy, copy changed test files, run node_modules/.bin/vitest; zsh needs an array for file lists, macOS sed needs `-i ''`. Full suite took ~11 min on a loaded machine (use a background-wait loop).
