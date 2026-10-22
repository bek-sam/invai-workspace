---
name: scan-ignore-regex-probe
description: How to judge a gitleaks ignore line_regex change (T-33-2): base vs generated config on scratch lines with the pinned image
metadata:
  type: feedback
---

- Generate the config with `python3 invai-infra/scan/ignores.py gitleaks scan/ignores.json invai-docs`, plus a base config of only `[extend] useDefault = true`; run the pinned image (`GITLEAKS_IMAGE` in scan/tools.env) on a scratch `src/waves/*.md` tree with both, compare (file, RuleID) sets. A probe line only counts if the base config flags it (`whsec_` after a quoted Stripe blank and short anthropic shapes were not flagged at base).
- Build blank-key lines from pieces in printf (`"OPENAI_API""_KEY"`) so nothing committed holds the blank-key form.
- T-33-2 finding: the widened tail hides tokens inside URLs and `{...}` values; flagged as non-blocking for security-reviewer.

**Why:** cheap (2 docker runs) and proves exactly what an allowlist hides.
**How to apply:** any scan/ignores.json change. See [[shell-tool-gate-probe-checks]].

- 2026-10-12 T-38-4: (1) run the pinned gitleaks on invai-docs dir + git *after* the author's report commit; the report quoted the flagged phrase and made a new hit. (2) Check every "still caught" case sits at a path the entry's path_regex matches, or the line_regex anchor is never exercised. Prove it with an unanchored-prefix mutant, reading the test line from the docs file because the harness rebuilds it from the regex.
- 2026-10-12 T-38-4 r2: for a `commits`-pinned entry, mutate `scan/ignores.py` (line emitting `commits =`) to never emit it in an archive copy; the later-commit case must go red. In `dir` mode gitleaks paths start `/repo/`, so a `^waves/` path_regex never applies to the tree (tree assertions pass trivially).
