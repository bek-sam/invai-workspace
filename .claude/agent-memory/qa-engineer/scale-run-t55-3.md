---
name: scale-run-t55-3
description: T-55-3 phase 2 large-profile k6 run facts the next scale run needs (rate limits, REST shapes, seed gaps)
metadata:
  type: project
---
Large profile = ONE company (107k orders), so no cross-tenant skew. Per-company buckets (writes 120/min shared by production.scan and shipping.batchBuy, reads 300/min) are the first limit: 20 stations get 67% 429; latency never breaks (dash p95 48 ms, scan 20 ms).
Run recipe: k6 REST needs `x-contract-version: 0.19.0` + Origin header; `open()` only in init scope; reuse the session cookie via COOKIE env (1 password sign-in); real accepted scans need transferId + blank.variantId pairs from `production/queue?station=press`; label batch needs fromAddress set (seed lacks it) and imaging with IMAGING_DEV_ENDPOINTS=true started from a cwd with no .env.
EXPLAIN without psql access to the API's session: ALTER DATABASE ... SET session_preload_libraries='auto_explain' + log_analyze, restart API, read `docker logs --since`. Docker exec can stall ~10 min (OrbStack); clock skew then.
