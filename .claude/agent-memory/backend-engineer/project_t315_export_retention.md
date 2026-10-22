---
name: t315-export-retention
description: T-31-5 gotchas - purgeBuyerPiiJob lives in orders/jobs.ts (not privacy-owned), zsh doesn't word-split in loops, log capture via vi.mock lib/log, scratch S3 script needs node_modules resolution
metadata:
  type: project
---

2026-10-10 T-31-5: `purgeBuyerPiiJob` is in `modules/orders/jobs.ts` and picks result fields one by one; a privacy card without an explicit grant on that file can't add counts there. Privacy-owned nightly job is `privacy.retentionSweep` (privacy/jobs.ts) — put new privacy counts there and flag the deviation if the wave's "Agreed interfaces" named purgeBuyerPiiJob.

2026-10-10 T-31-5: Bash runs zsh: `for pair in "a b"; do set -- $pair` and `read A B <<< ...` don't split; use `bash <<'EOF'` with `sed -n Np` per line (no `mapfile`, macOS bash 3.2).

2026-10-10 T-31-5: warning-content tests: `vi.mock("../../lib/log")` wrapping `logger(scope)` to push `{msg,data}` into a hoisted array (no existing pattern in the repo). A one-off .mts importing `@aws-sdk/*` by bare name only resolves from inside invai-backend (copy into `node_modules/.x.mts`, run, delete). Related: [[t301-print-files]].
