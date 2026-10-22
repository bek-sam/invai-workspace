---
name: scale-seed-t54-3
description: T-54-3 scale seed facts the next scale-test card needs: run recipe, timings, what is not seeded, traps hit
metadata:
  type: project
---
`pnpm db:seed:scale --profile small|mid|large` (src/db/seed/scale/): small 2-4 s, mid 45 s, large 137 s (2M rows, 757 MB); generation is ~3 s, the inserts are the cost. Not seeded: PINs, station tokens, shipments, buyer_pii (a floor/label k6 run needs them from another card).
Run recipe with no .env: INVAI_SKIP_DOTENV=1 plus DATABASE_URL, MIGRATION_DATABASE_URL, REDIS_URL (/10), S3_BUCKET, S3_ENDPOINT closed port, IMAGING_URL closed port, BETTER_AUTH_SECRET/URL, WEB_ORIGIN, and FIELD_ENCRYPTION_KEY as `k1:` + base64 of exactly 32 bytes (44+ chars of other shapes fail "must decode to 32 bytes" mid-seed and leave a half-seeded company: recreate the DB).
**Why:** worktree vitest with S3_ENDPOINT on a closed port makes the harness global-setup die ("No test files found" is the symptom); use MinIO localhost:9000 (bucket invai-test) there. `pnpm` refuses a symlinked node_modules in a worktree: call node_modules/.bin/tsx or vitest directly.
A full backend suite takes ~14 min when another suite runs; it exceeds the 600 s foreground limit, so run it with run_in_background and poll. If `docker ps` hangs (OrbStack) a running suite sits silent for an hour: probe docker first, then `orb stop; orb start` and `compose up -d`.
2026-10-14 T-55-3: scale seed now seeds PINs/tokens/shipments/buyer_pii (floor creds in SEED_OUTPUT_FILE); plain-seed row-counts --check already fails on profit_lines (+18) at base, deterministic across runs; plain seed runs fine with imaging down (50 s). Large 244 s under load.
2026-10-14 T-55-3: never slice a file edit with python `s.index("const bad")` on a test file with repeated names; it ate 100 lines. Anchor replaces with assert on a unique string.
