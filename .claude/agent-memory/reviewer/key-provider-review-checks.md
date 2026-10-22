---
name: key-provider-review-checks
description: Checks that proved useful reviewing the field-encryption key provider (T-32-2): worktree when the tree holds others' WIP, direct bins, AAD both-sides mutation, probe scripts need node_modules + process.exit
metadata:
  type: feedback
---

2026-10-10 T-32-2 (field-key provider, approve):
- Shared working tree had T-32-3's uncommitted deps: `git worktree add /tmp/<name> <sha>` + `ln -s <repo>/node_modules` + `cp .env`. `pnpm typecheck` there tries to re-install (lockfile differs) → use `./node_modules/.bin/tsc`, `biome`, `vitest`, `tsx` directly. `git worktree remove --force` + `prune` after.
- Mutating `setAAD` on one side only makes every unwrap fail (8 red); the sharper proof is dropping AAD on wrap AND unwrap, which leaves only the relabel/changed-id cases red (2). Do both.
- Probe `.mts` scripts in the scratchpad need `ln -s <repo>/node_modules scratchpad/node_modules` (drizzle imports) and an explicit `process.exit(0)` after `closeDb()` (fixtures pull in auth/BullMQ handles that keep the process alive; without it the call hangs and gets backgrounded).
- macOS has no `timeout` → rc=127 and the command never ran. Processes that exit at init don't need it.
- Setting `REDIS_URL` to the card's Valkey DB makes the test global-setup use that DB unchanged, so `flushdb` it afterwards (242 keys left behind by one full suite).
- Full suite in a `/tmp` worktree: `imaging/contract.test.ts` fails with `spawnSync uv ENOENT` (no `../invai-imaging` sibling, `uv` not on PATH); re-run that one file from the real repo with `~/.local/bin` on PATH to clear it.
- Leak check recipe: generate a fresh master, wrapped key and a wrong master; grep each log for the base64 values of all of them plus the static key value from `.env`.

**Why:** these cost time or gave false reds during the review. **How to apply:** any card touching `src/lib/crypto.ts`, key material, or start-time init in a shared tree.
