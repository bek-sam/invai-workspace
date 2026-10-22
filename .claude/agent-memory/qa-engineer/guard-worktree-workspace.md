---
name: guard-worktree-workspace
description: Testing a path guard derived from import.meta.url in a /tmp worktree; case-fold tests need non-existing dirs
metadata:
  type: project
---
T-56-5: guard.ts derives the workspace from its own location, so in a worktree under /tmp it sees /tmp (where other agents leave `invai-*` symlinks). Mutant-run the guard from `<worktree>/src/ws/invai-backend/src/db/seed/scale/` (5 levels up = fake workspace). Pinned test Redis DB must be 10-14 even for plain vitest in a worktree. realpath on APFS canonicalizes the case of existing dirs, so a lowercase-compare test must use a folder that does not exist yet.
