---
name: t283-amazon-retention
description: T-28-3 Amazon 18-month sweep - guard-bash blocks heredoc appends to source; vi.mock audit wrapper proves per-company failure isolation; tests run on per-run cloned DBs
metadata:
  type: project
---

2026-10-09 T-28-3: `cat >> file <<EOF` into a source file is blocked by guard-bash ("script doesn't exist yet"); append with the Edit tool on the file's last lines instead.

2026-10-09 T-28-3: to prove "a failing company is logged and the rest continue" in a cross-tenant sweep, `vi.mock("../../lib/audit")` with a wrapper that throws for a Set of company ids (delegating to the real `audit` otherwise); the batch tx rolls back as a whole, so assert the failed company's rows are snapshot-equal.

2026-10-09 T-28-3: a scratch DB for a tsx exercise is `docker exec local-postgres-1 psql -U invai -d postgres -c "create database X owner invai"` then `MIGRATION_DATABASE_URL=... DATABASE_URL=invai_app@.../X pnpm db:migrate`; grants come from migrations. Importing the service with env.isTest=false registers BullMQ schedulers in the pinned Redis DB: flush that DB after. Related: [[scratch-stack-tips]].
