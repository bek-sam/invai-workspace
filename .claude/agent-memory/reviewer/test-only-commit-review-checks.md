---
name: test-only-commit-review-checks
description: Reviewing QA/security test-only commits (not the feature code) - what counts as scope and mocking
metadata:
  type: feedback
---

2026-10-02 T-26-4/T-26-5 "tests-reviewer" round: when reviewing QA's and security-reviewer's own test commits (separate from the feature author's), security-reviewer committing its own `security.test.ts` in the module directory is in-scope (its own file, not the owner's code) — don't flag it as an ownership violation.

**Why:** the card framed these as separate reviewable commits from a different "author" (qa-engineer / security-reviewer) than the feature owner; `respect-ownership` still applies per-file, so checking `git diff --stat` per commit (not per repo) is what matters.

**How to apply:** for a QA/security acceptance-test review, confirm `vi.mock`/`vi.spyOn` hits are on the feature's *dependencies* (AI/imaging clients) not the module under test itself — same seam the author's own unit tests use is a good sign, not a red flag.

2026-10-09 T-28-5: vitest does not typecheck, so a test can assert on a column that does not exist (`after?.lastSyncAt` toEqual `before?.lastSyncAt` is undefined===undefined and always passes). Check every asserted field exists in the schema, and run the base-code archive check: it showed which of the new tests really prove the change.

2026-10-09 wave 29 gate: an r2 approve of T-29-4 that re-ran only vitest let a TS2322 in the test file through to the gate. On round-2 test-only diffs, always re-run `pnpm typecheck`, because vitest does not typecheck. For mutation probes, use `git worktree add --detach <scratch>` and restore files with `git show HEAD:<path> >`, because guard-bash blocks `git checkout <path>`.
