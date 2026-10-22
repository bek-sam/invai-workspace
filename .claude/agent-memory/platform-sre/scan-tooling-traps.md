---
name: scan-tooling-traps
description: T-31-4 pnpm scan facts - where outputs live, gitleaks dir-mode paths, trivy base image gaps, Docker build slowness
metadata:
  type: project
---

2026-10-10 T-31-4: `pnpm scan` output must stay outside invai-infra (a copy of repo trees inside it broke `biome check`; default is $TMPDIR/invai-scan). gitleaks `dir` reports absolute paths (`/src/...`), so allowlist path regexes need `(^|/)`. Pinned base digests lag Debian/Alpine fixes, so the Dockerfiles run a targeted `--only-upgrade`/`apk upgrade`. Image rebuilds can take 30+ min on this link (npm tarballs ~30 KiB/s); run them in the background and `full.sh up` re-uses them. Never read `invai-backend/.env` (real AI key): scan only `git ls-files -co --exclude-standard` exports.
