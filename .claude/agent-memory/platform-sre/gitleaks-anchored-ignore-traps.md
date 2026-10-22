---
name: gitleaks-anchored-ignore-traps
description: T-33-2 - anchoring the docs blank-key ignore; the architect's suggested regex was too strict for real history, and test lines must be built from pieces
metadata:
  type: project
---

An anchored line_regex for `docs-blank-key-examples` must still match ~14 hidden history/tree lines: prefixes like `PORT=3000 ...`, `IMAGING_URL=http://...`, a backtick/semicolon right after the pair, and review text quoting the regex itself. The architect's suggested short-value tail made `pnpm scan` red.

**Why:** the lines are in committed history; no new ignore entries allowed.
**How to apply:** after any regex change, compute every finding in `$TMPDIR/invai-scan/gl-invai-docs-{git,tree}.json` against it (git show commit:file for history) before running `pnpm scan` (it takes ~10 min); never quote the regex or a blank pair in docs/reports (it becomes a new finding). Build test lines from pieces in scan.test.sh. Tool runs over 10 min go to background; read the task output file.
