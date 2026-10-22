---
name: release-cli-review-checks
description: Proving compiled release CLIs (bootstrap/migrate/seed) on a throwaway Postgres: RDS-shape owner, zsh script traps, docker logs redirect order, calling an internal dist function
metadata:
  type: feedback
---
2026-10-10 T-30-2 / T-31-3: throwaway `pgvector/pgvector:pg17` on :5441/:5442, `docker rm -f` after.
- `ALTER SYSTEM SET log_statement='all'` and `SELECT pg_reload_conf()` must be two separate `psql -Atc` calls. Then `docker logs <c> > file 2>&1` (NOT `2>&1 > file`: docker logs writes to stderr and the file stays empty, every grep reads 0). Expect 0 plaintext password hits and 1 `SCRAM-SHA-256$4096` per CREATE/rotation.
- In-container `psql` is `trust`; only host-side connections go through scram. Do "old password refused" (28P01) and `system_user=scram-sha-256:…` checks from a host node/pg script whose dir symlinks the repo's `node_modules`. Putting ALTER SYSTEM + reload in one `-c` fails silently (transaction), making "0 plaintext hits" vacuous.
- RDS shape (non-superuser CREATEROLE owner, no REPLICATION): the initdb user (`POSTGRES_USER`) is the bootstrap superuser and cannot be demoted ("The bootstrap superuser must have the SUPERUSER attribute"). Start the container with `POSTGRES_USER=postgres`, then `CREATE ROLE invai LOGIN NOSUPERUSER CREATEROLE NOREPLICATION` + `CREATE DATABASE invai OWNER invai`. PG17 then gives `invai` an implicit ADMIN membership in the role it creates (reverse grant: must stay rc 0), and `ALTER ROLE ... NOREPLICATION` by that owner is refused with 42501 (so bootstrap must name it only when wrong).
- Shared-object ownership (`pg_shdepend.dbid = 0`): `CREATE DATABASE x OWNER invai_app` is the cheap probe.
- zsh does not word-split `$B="node x.js"`; a drift sequence in one Bash call silently runs nothing. Put it in a `.sh` with functions (`b() { node ...; echo "rc ${pipestatus[1]}"; }`) and `zsh file.sh`.
- Copy `dist/` + `drizzle/` to scratch with a `node_modules` symlink and run from `cwd=/`. To call a function tsup kept internal to a chunk, append `export { fn as __fn };` to the *copy* of the chunk and import it from a probe `.mjs` with the env vars `release-cli.test.ts`'s `baseEnv` lists.
- A shared Redis DB number (13/14) can hold stale jobs from earlier sessions (`job failed … not found` on boot); flush only after `client list | grep db=N` shows 0 clients.
- Load-bearing mutation for a GRANT-only bootstrap: `GRANT USAGE ON SCHEMA` → `GRANT USAGE, CREATE`, expect `schema_create: true` red. `grep process.argv[1] dist` / `grep '"tsx"' dist` catch argv-guard/tsx leftovers.
- The harness prints a `<claude-code-hint ...>` line into captured CLI output; a "blank first line" in a CLI log is that, not the CLI.

**Why:** two vacuous checks (empty docker log file, unsplit zsh variable) looked like passes until re-read.
**How to apply:** any card with release CLIs, DB roles/grants or a `migration` flag touching the release path.
