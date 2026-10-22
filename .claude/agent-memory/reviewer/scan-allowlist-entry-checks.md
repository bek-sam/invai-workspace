---
name: scan-allowlist-entry-checks
description: how to review a scan/ignores.json entry without printing the flagged span
metadata:
  type: project
---
Run `python3 scan/ignores.py check scan/ignores.json`, then `ignores.py gitleaks ... invai-docs` to a /tmp file and grep -c the path (do not print the toml). Prove the path regex matches one file with `find -name`. Print only field names and reason tail, never line_regex. scan.test.sh runs 34 checks (T-54-5).
