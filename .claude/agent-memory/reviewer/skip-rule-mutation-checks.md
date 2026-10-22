---
name: skip-rule-mutation-checks
description: Reviewing a new "skip unless X" branch (webhook/auto-import style): mutate the guard to always-skip and check the "still applies" tests fail
metadata:
  type: feedback
---

For a card that adds a skip branch with an exception ("skip unknown orders, known ones still apply"), mutate the exception to `if (true)` in a scratch worktree and run the card's tests.

**Why:** 2026-10-09 T-29-4: all 6 tests passed under always-skip. The "cancel applies" test used a Shopify refund (parsed as `order_cancelled`, never entering the branch) and the "update applies" test only counted rows. Etsy cancels arrive as `order_ref` and were untested. A 2-test probe (Etsy ORDER_CANCELED on a known order; Shopify update moving `channelUpdatedAt`) proved real code right and the mutant wrong.

**How to apply:** check which event kind each "regression guard" payload parses to, and that an update test asserts a changed field, not just a row count. Mock Etsy cancels receipt ids divisible by 10 (`mockEtsyReceipt`).
