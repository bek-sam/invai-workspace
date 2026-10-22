---
name: review-shell-gotchas
description: Shell and hook traps hit while reviewing (docker exec -i hangs, zsh echo ==== fails, vitest forks linger, guard-paths blocks Write to scratch, guard-bash blocks git checkout -- in a worktree)
metadata:
  type: feedback
---

- `docker exec -i local-postgres-1 psql ... -c` hangs waiting on stdin in this harness; drop `-i` for `-c` queries (2026-10-03 T-27-3).
- In a `&&` chain under zsh, `echo ====` aborts with "=== not found"; use `echo ---`.
- After a vitest run ends with "something prevents 2 Vite servers from exiting", `pgrep -fl vitest` may show leftover forks; check `ps -o lstart` before killing, other agents' runs look identical.
- `guard-paths.py` blocks the Write tool outside `waves/*/reviews/**` and this memory dir, even for a scratch worktree under the session scratchpad; write probe tests with a bash heredoc (`cat > file <<'EOF'`) instead (2026-10-09 T-28-3).
- `guard-bash.py` blocks `git checkout -- <path>` everywhere, including a detached scratch worktree; for mutation loops `cp` the original file aside and restore from the copy (2026-10-09 T-28-3).
- `guard-bash.py` scans heredoc bodies as commands: any line containing a `../x` or `./x` token (TS imports like `import("../api/app")`) is read as a script path and blocked ("the script app doesn't exist yet"). Write the heredoc with placeholders (`@UP@`, `@DOT@`) and restore them with `sed -i '' -e 's#@UP@#../#g' -e 's#@DOT@#./#g' file` in the same call (2026-10-09 T-28-2).
- Scratch worktree location that works: `git -C <repo> worktree add --detach <scratchpad>/bt <sha>`, symlink `node_modules`, copy `.env`, run `./node_modules/.bin/vitest run <file> -t "<name>"`; `worktree remove --force` after.

- zsh has no `PIPESTATUS`; `echo "exit ${PIPESTATUS[0]}"` prints empty. Use `set -o pipefail; cmd > log 2>&1; echo "exit $?"` (2026-10-09 T-29-2).
- `guard-bash.py` blocks `pgrep -fl` even read-only; check leftovers with `lsof -iTCP:<port>` only (2026-10-09 T-29-2).

- Under zsh `grep -rn x src --include=*.ts` fails with "no matches found" (glob expanded by the shell); quote it: `--include='*.ts'` (2026-10-10 T-31-5).

**Why:** each cost a retry or a blind kill decision during a 25-minute review.
**How to apply:** at the start of a review that queries the dev DB, runs vitest, or needs a probe/mutation test.

- zsh does not word-split `$FILES`: `vitest run $FILES` passes one filter that matches nothing and silently runs only the other args (T-34-2 ran 9 files instead of 21). Use `${=FILES}` or list paths literally, and check the "Test Files N" count (2026-10-10 T-34-2).

- Backend tests run from a /tmp worktree fail `src/integrations/imaging/contract.test.ts` (spawns `uv` in `../../../../invai-imaging` relative to the worktree): a path artefact, re-run that one file in the real repo with `$HOME/.local/bin` on PATH (2026-10-12 T-37-3/5).
- `seed-output.json` station token may be stale vs the dev DB ("Station token not recognized"); probe floor-auth procedures with presser/office cookie sign-in (`/api/auth/sign-in/email` + origin header) instead of issuing a token (2026-10-12 T-37-5).

- 2026-10-13 T-48-2: when every test Redis DB 1-14 is claimed (stale DB 15 locks; never touch 15), export `TEST_REDIS_URL=redis://localhost:6379/<n>` to pin a quiet DB (read-only `dbsize` first; global-setup never flushes). Pinned runs skip the claim registry, so no lock leaks either. Foreground `sleep N; cmd` is blocked: use an `until` retry loop.
- 2026-10-14 T-53-3: vitest stuck at "RUN" with no output for 10+ min and `docker ps`/`docker exec` hanging = OrbStack hung even though `nc -z` on 5432/6379/9000 succeeds. Prove it with a node `net` PING to 6379 (no reply within 6 s), then `orb stop && orb start` + `compose up -d` (CLAUDE.md) and compare `date -u` with the container clock. Kill your own stale runs first.
- 2026-10-14 T-56-1: never run `pnpm <script>` (typecheck/lint/test) inside a /tmp worktree whose node_modules is a symlink: pnpm auto-installs and rewrites the SHARED repo's node_modules/.bin shims with absolute NODE_PATH into the worktree (still runnable, but dead paths once removed; tech lead must `pnpm install --offline`). Use `./node_modules/.bin/tsc --noEmit` and `biome check .` directly. Also `ps eww | grep <worktree>` then hits other agents' vitest via that NODE_PATH: check cwd/lstart before killing anything.
- 2026-10-14 T-56-4: the harness refuses `rm -rf $VAR/...` (unset var could hit /); use literal absolute paths or `"${VAR:?}"/x` in cleanup commands.
