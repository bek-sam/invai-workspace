---
name: worktree-env-without-dotenv
description: Backend vitest in a /tmp worktree with no .env (wave 51 rule): the minimal by-name env that works, plus a wc -l check before committing reviews
metadata:
  type: feedback
---
Since wave 51 no .env may be copied, sourced or printed (OI-56). A backend worktree test run works with only these set by name on the command line: DATABASE_URL (invai_app) and MIGRATION_DATABASE_URL (invai) on localhost:5432/invai (the harness swaps in its own per-run test DB), REDIS_URL=redis://localhost:6379 with NO db number (a db suffix is read as a pin and must be 10-14), BETTER_AUTH_SECRET (>=32 chars, fake), BETTER_AUTH_URL and WEB_ORIGIN (any URLs), FIELD_ENCRYPTION_KEY (>=40 chars, fake base64), and S3_BUCKET=invai-test plus S3_ENDPOINT localhost:9000, the MinIO local user/password from CLAUDE.md and S3_FORCE_PATH_STYLE=true (else CredentialsProviderError). Put them in a run script under /tmp and loop mutants with perl -0pi on a copy of the original file.

**Why:** T-51-1 review: three failed starts before this set worked; the author's earlier attempt sourced .env and leaked a line.
**How to apply:** any backend mutant/base run in a worktree. Also run wc -l on the review file before the first commit (T-51-1 needed a trim commit; never --amend). See [[shared-docs-repo-commit-rules]], [[env-gate-review-checks]].
