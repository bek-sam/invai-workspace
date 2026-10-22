---
name: account-security-web
description: How wave 28 web handles lockout, PASSWORD_REUSED and required two-step sign-in, and exercise gotchas
metadata:
  type: project
---

Logic lives in `invai-web/src/features/account/mfa.ts` (pure, unit-tested); `/setup-two-step` sits outside `_app` so the redirect can't loop, and it leaves only when the Better Auth session shows twoFactorEnabled (not when `me` says so).

**Why:** `me.get` is exempt from MFA_REQUIRED, but a stale `me` could otherwise bounce user between setup page and app.
**How to apply:** repeated headless sign-in exercises hit the per-IP sign-in rate limit (429, "Too many tries"); wait a few minutes between runs. Hooks block running a script created in the same Bash call: Write it first, run it next call. `pnpm build` needs `VITE_API_URL`.
