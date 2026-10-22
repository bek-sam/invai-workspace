---
name: key-prefix-guard-review-checks
description: Reviewing storage-key / company-prefix guards (isCompanyKey, out-key parsing): mutation cases the shipped tests tend to miss
metadata:
  type: feedback
---

When a card adds a key-prefix guard with a secondary "fail closed" parse (e.g. T-31-1 `outKeyCompany`
reading the company from the first segment of an out key), mutate the parse separately from the
`isCompanyKey` check. Test cases like `../<shop>/x`, `artwork/x`, `not-a-uuid/x` stay green under a
removed parse because `isCompanyKey` rejects them anyway; only out keys whose first segment IS the shop
(`<shop>/../x.png`, bare `<shop>`, `<shop>/`, `<shop>//x`) discriminate. Write a throwaway probe test in
the git-archive copy (heredoc, not Write) and run it on real code and under the mutation.

**Why:** T-31-1 mutation B stayed green on the shipped test; the real code was fine (probe proved it),
so it was a non-blocking test-gap note, but without the probe I could not have said which.

**How to apply:** any `*Key` input or out-key derived tenant check; also check imaging-side truthiness
(Python `if req.values.get(name)` downloads whitespace keys, so the backend must strip them).
