---
name: iam-static-test-review-checks
description: Reviewing invai-infra IAM/permissions static tests (files-iam.test.sh) - spread-override escape probe, base-vs-new node eval
metadata:
  type: feedback
---
2026-10-13 T-50-2: line-anchored `permissions:` checks miss a later spread in the same object. `...{permissions: X}` is caught only by tsc (TS2783); `...(cond ? {permissions: X} : {})` passes both test and tsc. Probe it and suggest a per-block token count.
**Why:** anchored-regex tests only look at lines that start with the key.
**How to apply:** for any sst.config.ts text-anchor test, run the conditional-spread mutant. To prove "api/worker unchanged", import the base and new files-access.ts (from git show into scratch) with `node --experimental-strip-types` and compare the evaluated statements. Run the mutants with the repo script and `INFRA_DIR=<worktree>`. The worktree tsc needs `node_modules` and `.sst` symlinked; the web/floor csp TS2307 errors there are expected.
