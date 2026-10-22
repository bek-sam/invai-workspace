---
name: shared-docs-repo-commit-rules
description: Never `git commit --amend` in invai-docs (shared, other agents commit concurrently); fix a review file with a follow-up commit; keep the file under 40 lines before the first commit
metadata:
  type: feedback
---

Never `git commit --amend` in `invai-docs` (or any shared repo). Fix a too-long or wrong review file
with a second plain commit (`T-<n>-<k> review r<r>: trim`). Count lines (`wc -l`, keep <= 40 including
the trailing newline) *before* the first commit so no follow-up is needed.

**Why:** T-31-1 (2026-10-10): the tech lead committed `wave 31: log T-31-3 build` on top of my review
commit within seconds; my `--amend` folded my trim into their commit (78f9199, their original 08651ed
left in the reflog). The repair (`git reset --soft`) was refused by the permission classifier as
destructive, so the mis-shaped commit had to stay and be reported.

**How to apply:** every commit in invai-docs is append-only; if a mistake lands, report the sha pair to
the tech lead instead of rewriting.

2026-10-10 T-32-4: repeated the slip (43-line files committed, trim needed a 2nd commit). Make `wc -l` part of the same Bash call as `git commit` (`[ $(wc -l <f) -le 40 ] && git commit ...`).
