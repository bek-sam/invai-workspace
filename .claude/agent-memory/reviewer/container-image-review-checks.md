---
name: container-image-review-checks
description: How to review a Dockerfile/compose-profile card (T-30-3): image inspect, history grep, find inside images, full.sh proof, shared-state before/after
metadata:
  type: feedback
---
2026-10-10 T-30-3 (approve):
- zsh traps: `for p in "repo sha"` doesn't word-split and `$i:local` applies the `:l` modifier; wrap loops in `bash -c '...'`.
- Images: `docker image inspect --format '{{.Config.User}} {{json .Config.Healthcheck.Test}}'`; `docker history --no-trunc` hits for key/secret are usually upstream base layers (GPG_KEY, curl/gnupg); `docker run --rm --entrypoint sh <img> -c 'find / ...'` for .env/.git/seed-output/tests.
- Shared-state proof: record `invai` company count, `valkey-cli -n 0 dbsize`, `invai-backend/seed-output.json` mtime before and after the full-stack run.
- Host seeds into a scratch DB are safe only if every DB/Redis/secret var is exported (Node `loadEnvFile` won't override existing vars) and `reset.ts`/seed guards (non-zero Redis DB, SEED_OUTPUT_FILE) hold.
**Why:** these gave all AC evidence for an infra card in ~15 min. **How to apply:** any Dockerfile/compose card.

2026-10-10 T-31-4 (changes-required):
- Re-run a scan gate at HEAD *after* the author's report commit: the scan report itself quoted `KEY=` lines and turned gitleaks red (author's rc=0 predated it).
- Native-addon claims ("prebuilt present"): probe in the image, e.g. `node -e 'require("msgpackr").isNativeAccelerationEnabled'` from the package dir; arm64 msgpackr-extract ships musl-only, false on glibc.
- Prove ignore expiry without edits: copy ignores to /tmp and pass `SCAN_IGNORES=`; action SHAs via `git ls-remote` (gh api 404'd).

2026-10-10 T-31-4 r2 (approve):
- Gitleaks allowlist proof: `git clone` the repo to /tmp, run the pinned gitleaks image with the generated toml vs the toml minus the entry (count delta = what it hides), then a throwaway commit with a random 40-char key on the same path + line form. Line regexes like `KEY=\s+KEY2=` hide `KEY= KEY2=<real>`: check the value is anchored empty.
- zsh: `rm a cfg-*.json` with no glob match aborts the whole rm; list files explicitly.
