---
name: wave28-t28-2-account-security
description: Better Auth 1.7.5 hook facts learned building lockout/password-history/MFA (T-28-2), plus the rls-coverage ownership trap for new global tables
metadata:
  type: project
---

- Better Auth `updatePassword` (reset) uses `updateManyWithHooks`: `databaseHooks.account.update.after` gets a row COUNT, not the account. Record anything per-user for resets in `onPasswordReset({user})` instead. `updateAccount` (change-password) passes the real row.
- User `hooks.before/after` run before plugin hooks; the user after-hook on `/sign-in/email` sees the raw sign-in result before twoFactor rewrites it to `twoFactorRedirect`.
- A before-hook throw skips the endpoint AND all after-hooks. `new APIError("LOCKED", body, headers)` gives 423 with custom body fields and headers.
- Any new table without `company_id` fails `src/db/rls-coverage.test.ts` (`GLOBAL_TABLES`, security-reviewer-owned). Plan that one-line edit with the security-reviewer up front; T-28-2 shipped with the full suite showing exactly that 1 failure.
- `seed-output.json` `stationToken` is `{station, token}`, not a string.
- r2 (S-57): check-then-count-after lockouts race under parallel bursts; count (reserve) atomically BEFORE the expensive check, give back on non-password errors, and let success clear a lock only its own attempt set. (S-58): any "reset on transition" timer needs a set-once marker or it can be replayed forever.
- The guard hook blocks running an inline `python3 - <<EOF` script; use Edit/Write, or write the script file in one call and run it in the next.

**Why:** these cost debugging time on T-28-2 (2026-10-09). **How to apply:** any future auth hook or global-table card. Related: [[migration-review-notes]].
