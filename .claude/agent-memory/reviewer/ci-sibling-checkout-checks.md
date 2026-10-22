---
name: ci-sibling-checkout-checks
description: New infra CI steps that read sibling repos (../invai-backend) crash in CI, which checks out only invai-infra; run the test in an infra-only archive copy
metadata:
  type: feedback
---
2026-10-13 T-51-2: `secrets-wiring.test.sh` reads `../invai-backend/src/env.ts`; ci.yml `check` checks out only `invai-infra`, so the new `pnpm secrets:test` step dies with FileNotFoundError. Locally everything is green.
**Why:** the workspace has siblings side by side; GitHub runners do not (deploy.yml checks out siblings with a deploy key, ci.yml does not).
**How to apply:** for any new CI step, `git archive <sha> | tar -x -C <tmp>/ci/invai-infra` and run it there alone; also `gh run list -w CI -L 3` to see whether the job is already red before blaming the card. Gate verdict changes: replay the new function on the backend section of the latest `.gate/run-*.log` to prove a correct run still passes.
