---
name: scratch-db-launcher-review-checks
description: Reviewing scratch-database launchers (evals, seeds) - concurrent-run collision probe, signal probe per target, URL-error echo of passwords
metadata:
  type: feedback
---
2026-10-14 T-53-2: tests that CREATE DATABASE with fixed names (or afterAll dropping a name prefix) on the shared Postgres cluster go red when two vitest runs overlap; the harness only isolates its own invai_test_<pid> DB. Probe: run the test file twice at once from a worktree (`(vt.sh f &) (vt.sh f &) wait`), 4/4 red was blocking.
Signal drop proof: run the launcher under `perl -e 'setpgrp(0,0); exec @ARGV' tsx probe.ts`, then INT the node child, the tsx parent and the group (`kill -INT -- -$P`), plus TERM; wait for the child before counting pg_database, or the count is read mid-drop.
Node `new URL(bad)` throws a TypeError whose printed `input` holds the whole URL incl. password: any `console.error(err)` around URL parsing of env values leaks it.
**How to apply:** any card that creates/drops DBs, schemas or buckets by name, or parses env URLs in a launcher.
2026-10-14 T-54-3 (scale seed): pg-connection-string 2.14 always takes the database from the URL path (query `?database=` is overwritten; only `socket:` reads `?db=`), so a path-only DB-name guard is sound. Worktree recipe: run `tsx src/db/migrate-cli.ts` / the entry directly (pnpm scripts fail on the symlinked node_modules), env -i with S3_BUCKET set too. Before "flush the assigned Valkey DB", read-only `dbsize` + key shapes: DB 12 held another stack's 193 live keys, so I used the card's empty DB and flushed only after confirming only my `bull:*:meta` keys were there.
