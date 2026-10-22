---
name: out-of-include-typecheck-and-evals
description: backend evals/ and floor e2e/ are outside tsc include; ad hoc tsconfig recipe; run pnpm evals on invai_test and on base worktree for proof
metadata:
  type: project
---

2026-10-11 T-36-4/T-36-3: `pnpm typecheck` in invai-backend and invai-floor has `include: ["src"]`, so `evals/**` and `e2e/**` are never typechecked.

**How to apply:** write a scratch tsconfig `{"extends":"<repo>/tsconfig.json","compilerOptions":{"typeRoots":["<repo>/node_modules/@types"]},"include":["<repo>/evals","<repo>/src"]}` and run `./node_modules/.bin/tsc --noEmit -p <it>` from the repo (without typeRoots it fails on `node`). Backend evals/market has 2 pre-existing errors; invai-floor has no @types/node, so its e2e can't be typechecked this way.
- Evals: override `DATABASE_URL` and `MIGRATION_DATABASE_URL` to `.../invai_test` (app role / owner role) so the throwaway tenant never touches the dev DB; empty key vars give mock mode. Run the base commit in a scratch worktree (`./node_modules/.bin/tsx evals/run.ts`) to prove the fix is load-bearing.
- CSP checks: `vite` / `vite preview --port 5195 --strictPort` in repo and base worktree (copy dist in), `curl -sI | grep -i content-security-policy`, `cmp`.
