---
name: gate-resource-sweep-checks
description: Reviewing gate per-run resources (DBs named by run id) and start-of-run leftover sweeps; stamp-age vs live-owner, mutant syntax trap (T-46-1)
metadata:
  type: feedback
---

2026-10-13 T-46-1 (changes-required r1): a leftover sweep that ages a resource by the stamp in its name used the gate START time (run id fixed at source), not creation time; with a 0-session snapshot as the only other guard it dropped a concurrent gate's live DB. Probe: export GATE_RUN_ID with a stamp 15 min old, run run_suite with a stub pnpm in the background, call the sweep from a second shell. Better guards: pid in name alive (`kill -0`), or creation time.
- Mutant trap: deleting the only line in an `if ...; then` body makes lib.sh a syntax error, so every test goes red for the wrong reason (23 FAIL). Replace with `:` and `bash -n` first.
- zsh sourcing lib.sh: `declare -F` means float in zsh, harmless noise; run probes under bash.

**Why:** both nearly produced a wrong verdict. **How to apply:** any gate/cleanup card that names, sweeps or drops per-run resources.
- 2026-10-13 T-46-1 r2 (approve): live probe of the pid guard: a `bash -c` holder with lib.sh sourced ignored zsh `kill` (TERM) and `wait` hung past the 2 min tool timeout; start the holder as a plain `sleep` pid (no lib.sh) or use `kill -9`, and give the call an explicit timeout.
