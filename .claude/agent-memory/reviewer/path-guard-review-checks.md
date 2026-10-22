---
name: path-guard-review-checks
description: Reviewing "refuse a path inside the workspace repos" guards (T-56-5 SEED_OUTPUT_FILE) - nested worktree layout, link-then-.. probe, real CLI probe on closed ports
metadata:
  type: feedback
---
2026-10-14 T-56-5: a guard that derives the workspace from its own module dir sees `/tmp` in a flat `/tmp/<wt>` worktree (symlink tests break at base). Nest the worktree as `/tmp/<wt>/invai-backend` so the derived workspace has a real `invai-backend` (production shape) and mutants (check removed, toLowerCase removed, realpath removed, one `..` short) go red cleanly; the real-tree run proves the production workspace. Probe `insideRepoFolder` with a tsx .mts importing the guard by absolute path: `<dir>/link/../x` (link -> repo/src) slips through any "path.resolve, then realpath the nearest ancestor" design (lexical `..` before symlink). Real CLI probe: DB/Redis URLs on 127.0.0.1:1 so a passing guard fails only at connect.
**How to apply:** any path/output-file guard review; see [[scratch-db-launcher-review-checks]].
