---
name: auth-review-checks
description: Checks that paid off reviewing Better Auth hook work (T-28-2 lockout/password-history/MFA): seeded companies are demo:true, BA update paths differ for change vs reset, fire-and-forget hooks without .catch, grace-restart loopholes
metadata:
  type: project
---

- 2026-10-09 T-28-2: seeded Desert Bloom and Sun City companies are `demo: true` (`src/db/seed/index.ts`), so any rule that excludes sample workspaces (MFA requirement, billing) never fires for seeded logins; the owner's Chrome test needs a freshly signed-up shop. Check this before accepting "the seed keeps working" as proof of a demo-excluded rule.
- 2026-10-09 T-28-2: Better Auth 1.7.5 `/change-password` uses `internalAdapter.updateAccount` (row-level `databaseHooks.account.update.after` fires) but `/reset-password` uses `updatePassword` -> `updateManyWithHooks` (hook gets no row), so reset-side logic must live in `onPasswordReset`. Prove a change-side recorder with P->S->T then T->S refused, not just back-to-signup-password.
- 2026-10-09 T-28-2: `src/` has no `unhandledRejection` handler; a `void somethingAsync()` in an auth hook that does DB work before the never-throwing mailer is a process-crash path on a DB blip. Grep `void ` in hook code and look for `.catch`.
- 2026-10-09 T-28-2: a "restart grace when newly required" rule restarts on reactivation and re-invite too; probe deactivate+reactivate to document the refresh loophole.
- 2026-10-09 T-29-2: a new test that imports a new export (e.g. `errorKind`) fails on base at module load, which proves nothing about the behavior. Drop that import/test with `sed` in the base worktree and re-run so the behavioral assertion is the one that goes red.
- 2026-10-09 T-29-2: `Membership` in `src/api/context.ts` feeds `mfaState()`, so any `MfaMembership` field change forces a context.ts edit even when the card doesn't list it; judge it in-scope if it only maps columns.
- Probe recipe that worked: git-archive HEAD into the scratchpad, symlink node_modules, copy .env, heredoc the probe test into src/lib/ (placeholders for `../`, see review-shell-gotchas), run `./node_modules/.bin/vitest run <file>`; cost about 30 s per run.

**Why:** each of these would have been a missed finding or an unproven AC in the T-28-2 review.
**How to apply:** on any card with the `auth` flag or touching `src/auth.ts`, hooks, seed-excluded rules, or Better Auth routes.
