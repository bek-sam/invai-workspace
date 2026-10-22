---
name: review-checks-credits-jobs
description: Credit-charging job reviews - mutation proof via detached worktree (symlinked node_modules), backstop unique index masks the guard, scan base must exclude other cards' commits
metadata:
  type: feedback
---

Prove a once-per-X charge guard by mutating it in a detached worktree next to the repo (`git worktree add --detach ../<repo>-<card>r <sha>`, symlink `node_modules`, copy `.env`, run the single test with `-t`), then `git worktree remove --force`.

**Why:** 2026-10-02 T-26-4: removing `charged_at IS NULL` went red only through T-26-3's partial unique index `ai_credit_ledger_photo_ref_uq`, not the assertion. Report which layer caught it; the assertion count (8 vs 16) is the proof for the guard itself.

**How to apply:** any `chargeCredits`/ledger job with a run-twice test. Also pass the card's first commit's parent as the scan base (`scan-test-weakening.sh <repo> <first-sha>~1`), and discount "test-only branch" hits from sibling cards' commits in the same range.
