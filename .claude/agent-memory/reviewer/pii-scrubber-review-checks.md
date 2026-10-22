---
name: pii-scrubber-review-checks
description: Reviewing src/ai/pii.ts regex scrubbers - mask/restore token abuse, boundary mutants, worktree test-DB env, evals write the dev DB
metadata:
  type: feedback
---
2026-10-14 T-52-1: mask-scrub-restore designs (UUID guard) let planted private-use tokens split a phone during scrub; restore of an unknown index to "" rejoins the digits. sanitizeText keeps U+E000. Probe with a tsx script importing pii.ts by absolute path.
Off-by-one digit-bound mutants (min 8->9, max 15->14) survived the author's wide mutants (8->12): always run exact-boundary mutants.
Worktree vitest: DATABASE_URL must NOT name `invai` (auto-mode denies) nor `invai_test` (harness refuses its own devNames); use a placeholder name like invai_rvtpl_unused, the harness only takes host/creds and claims invai_test_<pid>. `pnpm typecheck` in a symlinked worktree tries an install: use ./node_modules/.bin/tsc and biome.
`pnpm evals` writes dev DB `invai` (createEvalTenant; assistant seed leaks a company if its seed throws): check `companies like 'Eval %'` read-only when a report claims dev DB untouched.
2026-10-14 T-53-1: a "moved stage" mutant (emails after the UUID mask) must re-insert the stage at the new spot; deleting the call alone is a removal mutant (44 reds, misleading). Hang-prone timing mutants: wrap vitest in `perl -e 'alarm 240; exec @ARGV'` with `--pool=threads` (no orphan forks), then show growth with a tsx probe at 5k/10k/20k/40k (x4 per doubling = quadratic). Quadratic seed for SEP-run regexes: let the run start anywhere (`(?:\+?1?SEP*)?` prefix). Worktree global-setup needs live MinIO creds by name (a closed S3 port fails setup). Check single-stop survivors separately from the card's combined mutant (`@` stop in quotedStart survived alone).
2026-10-14 T-54-4: a quadratic mutant makes the whole pii.test.ts hang past any alarm; run it with `-t "<timing describe>"` to get a clean red with the ms numbers. A 10-mutant batch all died at alarm 300 (exit 142) while two full suites ran, yet single re-runs took 5 s: treat 142 as inconclusive and re-run in batches of 5.
2026-10-14 T-55-1: pii.test.ts runs in a worktree with a minimal vitest config (include only pii.test.ts, no globalSetup; digest.test.ts needs env). An INTL mutant must change INTL_RE and INTL_GROUP together (INTL_RE alone survives via the trim callback). Timing mutants: `-t` one shape name, not a describe (describe-wide still hit alarm 200).
**How to apply:** any scrubber/sanitizer card or report that ran evals.
