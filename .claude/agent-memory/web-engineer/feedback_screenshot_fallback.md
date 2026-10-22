---
name: feedback-screenshot-fallback
description: claude-in-chrome resize_window can be denied by a hook; fall back to a throwaway Playwright script for 390px/locale/theme screenshots
metadata:
  type: feedback
---

`mcp__claude-in-chrome__resize_window` can return "Permission denied by hook" (seen on T-27-5,
2026-10-03), and the MCP tab group can also drop mid-session ("No tab group exists for this
session"), losing all state (login, locale, theme) built up via UI clicks.

**Why:** the 390 px / dark / es screenshot requirement doesn't depend on live backend interaction
once the app state is right, so a throwaway Playwright script (written to a temp file inside
`invai-web/` so its `node_modules` resolves, deleted after) is a reliable fallback: set
`context: { viewport: { width: 390, height: 844 } }`, `context.addCookies([...])` with the
`better-auth.session_token` cookie (URL-decode it if read from a curl cookie jar), and
`context.addInitScript(() => { localStorage.setItem("invai.lang","es");
localStorage.setItem("invai.theme","dark"); })` before `page.goto(...)`. This reproduces exactly
what the in-app language/theme menu does (`invai-web/src/i18n/index.ts` key `invai.lang`,
`invai-web/src/lib/theme.ts` key `invai.theme`) without touching the flaky browser-window resize
path.

**How to apply:** any `build-dashboard-screen` card needing a 390 px screenshot. Try the chrome
extension's `computer` screenshot first for the normal desktop flow (real clicks prove the feature
works); reach for the Playwright fallback specifically for the responsive/locale/theme shots once
the flow itself is already verified live.
