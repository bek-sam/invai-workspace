---
name: header-escape-review-checks
description: Content-Disposition / header-escaping reviews in imaging; quote() safe default survivor, venv-symlink worktree mutants
metadata:
  type: feedback
---
2026-10-13 T-51-4 B: for RFC 5987 `filename*` code, mutate `quote(x, safe='')` to the default `quote(x)` (keeps `/`): it survived all tests. Also try C1 kept and surrogate-strip removed apart from the card's named mutants.
**Why:** card mutants cover the filter classes, not the percent-encoder's safe set.
**How to apply:** imaging worktree = `git worktree add --detach /tmp/...` + `ln -s <repo>/.venv`, run `./.venv/bin/python -m pytest -p no:cacheprovider`; restore from a saved copy between mutants; unlink the venv before `git worktree remove --force`.
