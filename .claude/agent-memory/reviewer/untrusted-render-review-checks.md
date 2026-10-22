---
name: untrusted-render-review-checks
description: Reviewing safe rendering of model output in web (markdown AI mode) - layered guards hide parser regressions from DOM tests; guard-bash heredoc trap on review text
metadata:
  type: feedback
---

2026-10-09 T-29-3: web markdown-view renders images as ImagePlaceholder (never `<img>`), so a DOM test "no <img>" passes even with the AI-mode image drop removed. Mutate each guard separately and ask for parser-level assertions.
2026-10-09 T-29-3: probe isSafeAppPath-style checks with node (Node 24 strips TS types; `node file.mts` importing the absolute .ts path works, no tsx bin in invai-web). Encoded `%2F%2F`/`%5C`/`%09` stay same-origin paths; tab/newline must be rejected since the URL parser strips them into `//host`.
2026-10-09 T-29-3: guard-bash read a markdown-ish heredoc body (review text) as a script path and blocked it; write review files with the Write tool, commit in a separate Bash call.

**Why:** caught a surviving mutation that the author's tests missed; lost one call to the guard.
**How to apply:** any card rendering AI/user-supplied text in web or floor.
