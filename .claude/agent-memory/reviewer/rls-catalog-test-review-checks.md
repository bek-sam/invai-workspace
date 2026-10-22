---
name: rls-catalog-test-review-checks
description: Reviewing catalog-query RLS tests (TRUNCATE grants, SECURITY DEFINER owners): owner-by-membership gap, local invai is superuser, A11 scratch-DB recipe
metadata:
  type: feedback
---

2026-10-12 T-39-4: "owner bypasses RLS" checked as `c.relowner = o.oid` misses inheriting members of the owner role (PG object_ownercheck uses has_privs_of_role). Proof: role member of `invai`, owns 0 tables, owns a definer fn -> fn returned 2 tenants' rows vs 1 direct, test green. Fix predicate pg_has_role(..., 'MEMBER') (r2 approved; MEMBER also catches NOINHERIT members, USAGE misses them; test with GRANT ... WITH INHERIT FALSE). psql -c with several statements is one transaction: use separate -c flags.
**Why:** local `invai` is superuser (rolsuper t, bypassrls t), so author red proofs with invai-owned functions only exercise the rolsuper branch; the table-owner branch is untested locally.
**How to apply:** for any owner/bypass predicate, build a non-super member-owned case. Recipe: `create database invai_w39_rev_rls_test owner invai`, pin TEST_DATABASE_URL (invai_app) + TEST_MIGRATION_DATABASE_URL (invai), run `./node_modules/.bin/vitest run <file>` (global-setup migrates it); scratch roles prefixed, dropped after. In zsh use a shell function `P(){...}` not `P="docker exec ..."` (no word split).

2026-10-12 T-40-5 (bootstrap copy of the S-65 queries): same gap recurs, M4 (drop membership branch) survives the suite. Probe recipe that works: vitest file in a detached worktree, `runMigrations(ownerUrl)` on `invai_test_bsdrift_<tag>`, `GRANT invai TO <member NOSUPERUSER>`, definer created by invai then `ALTER FUNCTION ... OWNER TO <member>`. Console output is swallowed by the test setup: write probe output with appendFileSync to a file. Also mutate the revoke's `a.grantor = c.relowner` filter (survived: false "revoked" claims untested).
