---
name: pinned-scratch-db-schema-mutant
description: Safe recipe for schema/migration mutants (index removed) without polluting invai_test_tpl; pinned scratch DBs per mutant (T-56-2, OI-58)
metadata:
  type: feedback
---
2026-10-14 T-56-2: a schema mutant through the unpinned harness migrates `invai_test_tpl`/`invai_test` (OI-58). Safe recipe: `docker exec local-postgres-1 psql -U invai -d postgres -c "create database invai_test_w56_<card>r_<pid>_<x> owner invai"` (one DB per schema state), export BOTH TEST_DATABASE_URL (invai_app) and TEST_MIGRATION_DATABASE_URL (invai) to it; `claimTestDatabase` then skips the template entirely. Index-removed mutant = delete schema line + 0048 sql/snapshot + parent journal in the worktree, run on its own DB; re-running head on that DB later doubles as the upgrade-path proof. Drop with `drop database ... with (force)`.
**Why:** an unpinned mutant run broke the shared test template for everyone.
**How to apply:** any migration-flag card; also run drizzle-kit generate directly in the worktree for the "no changes" check. See [[migration-and-shared-repo-review-checks]], [[worktree-env-by-name]].
