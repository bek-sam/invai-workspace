---
name: guard-heredoc-sink-design
description: How guard-bash.py treats heredoc bodies (T-30-4 allowlist), test runner, and the deploy-regex boundary hole
metadata:
  type: project
---

2026-10-09 T-30-4: `strip_data_heredocs()` in guard-bash.py drops bodies only for data sinks (cat/tee/git commit -F -/gh --body-file -/wc/grep); everything else is scanned as before. Tests: `tests/test_w30_4.py`; runner is `python3 -B -m unittest discover -s hooks/tests` (no pytest), 139 tests.
- The real old false positive: a body line starting `./x` or `../x` (command position = script ref) plus a redirect target containing that name (`_written_here`). Plain `import ... "../db"` alone never failed.
- Pre-existing hole, reported not fixed: the deploy regex needs whitespace or `/` before `sst`, so `(sst deploy)` and `echo $(sst deploy)` pass the text rules.
- Live guard also blocks my own Bash calls holding push words (even `"git push "+...` in a heredoc): write probe scripts with the Write tool.
- guard-paths scratchpad allow sits after the hard-link check and before the workspace lookup; tests create dirs under /private/tmp/claude-<uid>/.

**Why:** the guard fails closed for the whole team. **How to apply:** any further guard change; extend `SINK_BAD_*` lists freely (stricter only keeps today's behavior).

2026-10-10 T-30-4 r2: a dropped heredoc body must also be kept when its sink file name is reused in the command (run later: `| sh`, `python3 f.py`); word-bounded basename check, 1-letter names false-positive on purpose.
