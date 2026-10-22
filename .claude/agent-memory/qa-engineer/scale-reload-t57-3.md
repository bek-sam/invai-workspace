---
name: scale-reload-t57-3
description: T-57-3 reload-load run facts - creds path, burst masking, replay executor
metadata:
  type: project
---
From a /tmp worktree the scale-seed guard treats /tmp as the workspace and refuses SEED_OUTPUT_FILE under any /tmp/invai-* folder; write creds to /tmp/<other>/. A 600-token reads burst hides a steady 101% load for a 10 min run (admitted 2,991 of 3,300 capacity), so state steady-state share, not only 429 count. Schedule replay = per-vu-iterations with sleep-until-start+t (exec.scenario.startTime); dashboard container must start after the floor log shows "running (" because setup takes ~80 s of station logins.
