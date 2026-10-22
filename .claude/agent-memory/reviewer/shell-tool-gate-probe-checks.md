---
name: shell-tool-gate-probe-checks
description: How to review infra shell tools wired into the gate (contracts-check T-32-4): exercise a lib.sh function alone, mutants via env override, bash 3.2 at /bin/bash
metadata:
  type: feedback
---

- Gate lib functions (`scripts/gate/lib.sh`) source cleanly with only `LOG_FILE`, `WORKSPACE_DIR`, `INFRA_DIR` set. To hit a FAIL branch without the full gate, point `INFRA_DIR` at a scratch dir holding a one-line wrapper script that execs the real one with extra args (later `--flag` wins).
- `/bin/bash` is 3.2.57 and is the `bash` on PATH: running under it is the bash-3.2 proof; shellcheck is not installed.
- Test suites with a `CONTRACTS_CHECK_SCRIPT`-style override let you run your own sed mutants (copy into `<dir>/scripts/`, rewrite `INFRA_DIR=` to the real path).
- Consumer-integrity proof: hash `git status --short` + `readlink node_modules/@invai/contracts` per consumer before/after.
- actionlint: `rhysd/actionlint@sha256:...` pin lives in `invai-infra/scan/tools.env`; run `docker run --rm -v <repo>:/repo:ro -w /repo <img> .github/workflows/x.yml`. Image digest: `docker buildx imagetools inspect <img>:<tag>`.

**Why:** T-32-4 and backend CI commit review (2026-10-10) needed these; card forbade a full gate run.
**How to apply:** any infra script/gate/CI review. See [[ci-workflow-review-checks]].

- 2026-10-11 T-36-1: live `pnpm dev:all` probe: start with `/bin/bash -c 'set -m; (VARS nohup pnpm dev:all > log 2>&1 </dev/null) & echo $! > pgidfile; disown'`; macOS `ps -g` is not by pgid, use `ps -A -o pid=,pgid=,command=`. Service processes sit in their own pgids, yet TERM to the top group stopped all; confirm with lsof on each port. Read env with `ps eww <pid> | tr ' ' '\n' | grep`. ports.sh-style resolvers: sed-mutate in a `worktree add --detach` copy, the test sources ports.sh from its own dir.
- 2026-10-11 T-36-5: gate tests that take `GATE_SRC_DIR` let you run mutants from a `git archive HEAD scripts` copy with `sed -i ''`, no worktree. Caution: a mutant that disables a host/DB guard runs the real `docker exec` against the dev Valkey (only SCAN+UNLINK `tb:*` there), so check DB counts first. zsh: `set -- $x` does not word-split; call scripts per repo.
- 2026-10-12 T-41-4: gate tests often source lib/scratch and test functions only; delete each call site in gate.sh too (start restore, paid-AI refusal survived). Mutant loop without rm: one `git archive <sha> scripts | tar -x -C <dir>/<mutant>` per mutant (the safety check blocks `rm -rf $var`). Also check `scratch.sh`-style backup files for overwrite by a second concurrent gate on alternate ports.
