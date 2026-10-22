---
name: t285-poll-skip
description: T-28-5 gotchas: poll vs manual sync is told apart by jobId; vitest does not typecheck tests.
metadata:
  type: project
---
syncConnection: `!jobId` means poll-started (jobs.ts:66 passes null); manual syncNow passes a jobId. Guard autoImport===false at run time, before adapter use.
Vitest does not typecheck: a test reading a nonexistent column (`lastSyncAt`; real name `lastPollAt`) passed as undefined===undefined. Run `pnpm typecheck` before committing tests.
Exercising a manual sync on the dev DB imports 1 mock order into Desert Bloom (not restorable). The guard hook blocks bash heredoc scripts written and run in one call; use the Write tool.
