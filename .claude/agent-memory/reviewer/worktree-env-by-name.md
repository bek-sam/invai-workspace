---
name: worktree-env-by-name
description: Running backend vitest in a /tmp worktree without any .env (wave 51 rule) - the exact env vars and formats the harness and env.ts need
metadata:
  type: reference
---
2026-10-13 T-51-4/T-51-5: worktree runs with no .env copy work with INVAI_SKIP_DOTENV=1 plus, by name: DATABASE_URL (invai_app), MIGRATION_DATABASE_URL (invai), REDIS_URL=redis://localhost:6379 with NO db path (a /1 path is refused: pinned DB must be 10-14; no path lets the harness claim 1-8), IMAGING_URL=http://127.0.0.1:1, BETTER_AUTH_SECRET (32+), BETTER_AUTH_URL, WEB_ORIGIN, FIELD_ENCRYPTION_KEY=k1:<base64 32 bytes> (keyId:base64 form, else encrypted-column tests fail), S3_ENDPOINT/S3_ACCESS_KEY_ID/S3_SECRET_ACCESS_KEY of local MinIO, S3_FORCE_PATH_STYLE=true. Write the runner with a quoted heredoc or the $(openssl) expands once at write time.
**How to apply:** any backend mutant run in a worktree; redirect `> log 2>&1` (not `2>&1 > log`). A full `pnpm test` exceeds 600 s now, so it backgrounds even with the max timeout: wait for its notification before handing back.
2026-10-14 T-55-5/T-55-3: DATABASE_URL/MIGRATION_DATABASE_URL must name the dev DB `invai` (harness derives its own per-run DB from it); pointing them at `invai_test` is refused by db-safety. `cd -P` into the /tmp worktree or vitest finds no test files (/private/tmp root). Scale-seed CLI guard needs DB names `invai_scale_*`; pg_dump --data-only + grep -F of the creds file proves no plaintext token/PIN.
