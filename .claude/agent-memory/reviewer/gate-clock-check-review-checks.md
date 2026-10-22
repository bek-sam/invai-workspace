---
name: gate-clock-check-review-checks
description: T-55-4 gate clock check review: mutant loop in worktree, hang mutant, stopped-stack ordering
metadata:
  type: project
---
Run sed mutants of gate.sh/clock.sh in a /tmp worktree, restore from a copy between runs. The kill-on-timeout-removed mutant hangs clock.test.sh (macOS has no timeout): run in background and pkill. The start clock check sits before `docker compose up -d`, so a stopped stack fails; accepted as non-blocking (A4.2 ruling), runbook line 207 stale.
