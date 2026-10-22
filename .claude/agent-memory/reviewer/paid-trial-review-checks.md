---
name: paid-trial-review-checks
description: How to verify a paid AI scene trial report read-only (ledger SQL, refusal timing, Valkey counter, fences, offline guard sweep)
metadata:
  type: project
---
2026-10-12 T-40-3 p2: verify a paid scene trial from the DB, not the report.
- Ledger: ai_jobs provider='openai' since W*_SINCE grouped by kind/status/cost; calls per scene = rows per entity_id.
- Cap refusals: compare photo_images updated_at of refused comps with the last call; run log says "refused before the provider call". Per-shop cap (caps.ts) counts done/costed rows, so retries use slots: A9's "+N scenes" truncates every run with retries (W39 t2, W40 r1).
- Valkey: `docker exec local-valkey-1 valkey-cli -n 12 GET ai:spend:platform:<day>`. Fences: `ps eww -ax | grep IMAGE_GEN_PROVIDER`, lsof :8102.
- Guard spot-check: copy compositions.jsonl + design png + one comp's scenes/* into scratchpad, `PYTHONPATH=. uv run python scripts/scene_guard_sweep.py --real <dir>` (errors on missing other comps but prints rows first).
- zsh: put the psql call in a function q(){...}; a $P string var is not word-split.
- 2026-10-12 T-41-5 p1: eval runners import src/env.ts statically, which loads .env into process.env before main(); any process.env read in main() (budget, since, IMAGE_GEN_PROVIDER) can come from .env. Probe: worktree .env + extra lines, tsx script imports src/env.ts then reads process.env. Only INVAI_PAID_AI is snapshotted pre-load.
- 2026-10-13 T-41-5 p2: check the report's causal paragraph against the earlier run's config (imaging sha, prompt version, retries): "different guards" was false (W40 p2 used the same 4df5474 + v5). Runner summary region_reasons (run.ts:300) join all attempts, so don't read them as final-attempt reasons.
