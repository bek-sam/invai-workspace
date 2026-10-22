---
name: t353-stored-errors
description: T-35-3 gotchas for fixed-sentence stored errors
metadata:
  type: project
---
ORPC errors from voidRejected/addressInvalid have fixed messages (detail only in data); only upstream() puts provider text in the message, so map UPSTREAM_FAILED by code. Pin scratch test DB with TEST_MIGRATION_DATABASE_URL / TEST_DATABASE_URL (invai_app) / REDIS_URL=.../13; create the DB via docker exec local-postgres-1 psql. No `timeout` binary on mac. Acceptance tests under src/integrations (shopify-live) assert stored provider text: report, cannot edit.
