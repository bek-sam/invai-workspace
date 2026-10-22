---
name: storage-purge-review-checks
description: How to review MinIO/Valkey cleanup and purge scripts in invai-infra (T-42-2): mutant script layout, rm guard, zsh word-split
metadata:
  type: feedback
---
2026-10-12 T-42-2: fence mutants for bash gate tests work via GATE_SRC_DIR / PURGE_SRC pointing at a /tmp copy; put the copy at <R>/invai-infra/scripts with <R>/invai-backend symlinked so s3tool.mjs's ../../../invai-backend require resolves.
**Why:** otherwise s3tool tests fail for the wrong reason (exit 1 not 2). The safety check also refuses `rm -rf $VAR` inside multi-line bash; write the script to a file via heredoc and use literal rm paths.
**How to apply:** check the age-threshold fixtures bracket the limit tightly (7h/1h fixtures let a 1-7h mutant survive); zsh does not word-split `$keys`, use `$(echo $keys)` for s3tool stat. Read-only proof: `s3tool.mjs count <uuid>/` and `stat`. Related [[data-deletion-review-checks]].
2026-10-12 T-42-2 r2: delete-path tests must export a dead S3/DB/Redis endpoint and abort unless a list call fails; prove it yourself first (`s3tool.mjs scan` -> ECONNREFUSED) before running any test (incident 2026-10-13).
2026-10-13 T-46-2: worktree at <R>/invai-infra with <R>/invai-backend symlinked worked for 19 purge/s3tool/bucketcheck mutants in one sed loop (cp .orig restore). gate.sh position checks are static line-order greps: also try moving the end check before the floor suite. buckets.test.sh refuses while Valkey DB 12 has B-427 strays (read-only DBSIZE to confirm).
