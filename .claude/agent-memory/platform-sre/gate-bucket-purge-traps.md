---
name: gate-bucket-purge-traps
description: T-46-2 facts - purge needs --bucket, mutant worktree layout for s3tool, test-stub design
metadata:
  type: project
---

2026-10-13 T-46-2: `purge-orphan-files.sh --bucket <name>` is required; `--apply` only in invai-gate (invai-local refused, OI-53). s3tool resolves ../../../invai-backend, so a mutant worktree must be /tmp/<x>/invai-infra with a symlink /tmp/<x>/invai-backend. A fence test must stub PURGE_S3_TOOL (not just purge_s3) to see the S3_BUCKET env and count requests; s3tool's own invai-gate delete fence hides an allow-list mutant otherwise. Mutants that only act across calls (cached ids) need a same-process two-call test, since helper subshells reset state. `grep -c` counts lines: use `grep -o | wc -l` for two matches on one line.
