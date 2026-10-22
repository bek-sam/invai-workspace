---
name: bucket-before-after-proof
description: invai-local before/after listing proofs get noise from a concurrent gate reseed; diff full listings and attribute prefixes via invai_gate.companies
metadata:
  type: feedback
---

2026-10-13 T-43-6: a raw `mc ls --recursive | wc -l` of invai-local moved 1694 -> 1692 during my full suite run, but the cause was a concurrent `gate.sh` golden path reseeding `invai_gate` (new company prefix added, old one prefix-deleted). The test run itself wrote nothing there.

**Why:** the gate's api/seed still uses `.env`'s bucket; only Vitest is hermetic.
**How to apply:** save the full listing to a file before and after (not just a count), diff, group changed keys by company prefix, and match each prefix against `companies` in `invai`, `invai_gate`, `invai_full` (read-only). Check `ps` for `gate.sh` running. Also a T-43-3 commit landed mid-run; note tree stability.
