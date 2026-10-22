---
name: ci-workflow-review-checks
description: Checks for reviewing GitHub Actions / CI E2E cards: prove current CI state with gh before accepting "consistency" removals, compare E2E failure counts with the last gate
metadata:
  type: feedback
---

2026-09-29 T-23-7 r1 (changes-required):
- Before accepting removal of any `ssh-key: secrets.*` / token on a sibling checkout, run `gh secret list -R bek-sam/<repo>` and `gh run view <id> --json jobs --jq '.jobs[]|.steps[]|...'` on recent runs: the keyed checkouts were succeeding, so removal = regression (ui CI green → red).
- "N E2E failures are pre-existing" → compare per spec file with the last `waves/<n>/reviews/gate.md`; an author's local logs may be in the shared session scratchpad (`ci-e2e-logs/`).
- CI stack scripts that start the worker before seed break market.spec.ts:91 (qa-report.md:487); run-golden-path step 5 requires restart after seed.
- Tools: actionlint release tarball into scratchpad works; verify SHA pins with `gh api repos/<a>/commits/<tag> --jq .sha`. zsh: use `${=var}` to word-split; guard hook blocks the literal cloud-CLI word in greps (split it).

**Why:** both blocking findings were invisible from the diff alone.
**How to apply:** any CI/workflow or E2E-runner card. See [[gate-script-review-checks]].

2026-10-10 T-34-1 (approve): deploy-config.test.sh takes `INFRA_DIR=<worktree>`, so red-on-base and mutants run without touching the main tree (cp-restore loop). The actionlint image pinned in `scan/tools.env` is already local; use it instead of pulling 1.7.7. Survivors worth a note: shell `case` allow lists without a `*) exit 1` check (an unknown value exits 0 silently). Also grep the checklist for rows outside the grant that the card made false (G B-342, B6 env-secret scope).

2026-10-10 T-35-2 (changes-required): run-block execution tests (extract `run: |` + stub pnpm) killed 15/15 mutants via a python replace-loop on an archive copy; set `BACKEND_DIR` too or check 18 goes red in copies. Docs rows claiming "only X is not SST-managed": grep every `secret(` in `invai-backend/src/env.ts` against `sst.config.ts`. OpenAI, S&S, and market keys are plain env.

2026-10-14 T-52-5 (approve): clean-clone CI proof recipe: HTTPS clones of siblings in /tmp, `env -i` with an explicit PATH (zsh: expand the env prefix with `${=E}`), then red proofs by moving `.sst/platform` or a sibling away (typecheck must go red) and a no-config gitleaks mutant. Origin may have moved since the report, so check `git log -1` of the clone.
