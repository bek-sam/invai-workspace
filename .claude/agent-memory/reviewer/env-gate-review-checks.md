---
name: env-gate-review-checks
description: Reviewing src/env.ts gates (paid-AI opt-in, key drops) - worktree red proof without the real .env, mutants that discriminate
metadata:
  type: feedback
---
2026-10-12 T-40-1: red proof of env tests in a /private/tmp git worktree needs a FAKE `.env` in the worktree root (global-setup requires DATABASE_URL, MIGRATION_DATABASE_URL, REDIS_URL, and S3_* from .env.example or s3 bucket create fails); never copy the owner's real .env (it holds a real OpenAI key). Use /private/tmp paths (vitest "No test files found" otherwise).
**Why:** the real .env has live keys; copying it is a leak risk.
**How to apply:** for env gates mutate: flag read after .env load (late-read bypass), mocks.ai on raw keys, lock applied in prod, key text in notice. Probe the real .env only with booleans printed, never key values. Also grep `new OpenAI|new Anthropic` to confirm every SDK client takes env's key (SDKs fall back to process.env).
