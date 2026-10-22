---
name: worktree-test-env-no-dotenv
description: Env vars to run backend vitest in a /tmp worktree with INVAI_SKIP_DOTENV=1 and no .env
metadata:
  type: reference
---
Set by name: INVAI_SKIP_DOTENV=1 NODE_ENV=test; DATABASE_URL=postgres://invai_app:invai@localhost:5432/postgres and MIGRATION_DATABASE_URL=postgres://invai:invai@localhost:5432/postgres (the base name must not be `invai` or `invai_test`: the safety check refuses it and the dev-DB URL is denied by the classifier; the harness only uses the server and claims a private per-run DB); REDIS_URL=redis://localhost:6379; fake BETTER_AUTH_SECRET (32+ chars) and FIELD_ENCRYPTION_KEY (40+ chars); S3_ENDPOINT=http://localhost:9000, S3_ACCESS_KEY_ID=invai, S3_SECRET_ACCESS_KEY=invai-secret, S3_FORCE_PATH_STYLE=true, S3_REGION=us-east-1, S3_BUCKET unset; AI keys empty. A fake encryption key makes ~45 unrelated files fail (fine for a load suite, not for evidence).
Mutant (c) "global lease" on qa-fairness crit-1 1-placement is racy (red ~1 in 7), S-81 cases catch it (and take 2-5 min each).
