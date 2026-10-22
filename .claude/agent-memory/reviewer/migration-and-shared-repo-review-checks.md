---
name: migration-and-shared-repo-review-checks
description: How to prove a drizzle migration wasn't hand-edited, and how to read scan-test-weakening hits when several cards share one repo
metadata:
  type: feedback
---

2026-10-02 T-26-3: prove a migration matches its schema by `git archive <commit>` into /tmp, delete that migration's SQL + snapshot, restore the parent's `_journal.json`, run `./node_modules/.bin/drizzle-kit generate --name <same>`, then `diff` the SQL. Identical = not hand-edited.

**Why:** the card rule is "never hand-edit a migration"; the regenerate-and-diff is the only evidence that holds (reading the SQL can't tell).
**How to apply:** every card with a `migration` flag; takes ~1 min with the repo's node_modules symlinked.

2026-10-02 T-26-3: `scan-test-weakening.sh <repo> origin/main` diffs the whole repo, so in a wave it reports other cards' `vi.mock` hits too. Map each hit's line to a file before judging; only this card's files count.
