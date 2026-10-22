---
name: review-checks-ai-provider
description: Checks that paid off (or were needed) when reviewing AI provider / SDK integration cards where no real key exists and tests stub the HTTP layer
metadata:
  type: project
---

Stub-HTTP tests cannot catch API-contract mistakes; read the installed SDK to close that gap.
**Why:** T-P8-ai-openai (2026-10-01) shipped an OpenAI provider with no key. The fetch stub proves request
shape and gateway accounting, but not what the live API rejects. Things worth reading in `node_modules`
instead of trusting the report: `ReasoningEffort` union (does `'none'` exist), `helpers/zod.js` +
`lib/transform.js` (strict schema throws on `.optional()` without `.nullable()`; grep prompt schemas for
`.optional(`), whether `store:false` loops replay reasoning items with `include: ["reasoning.encrypted_content"]`,
and whether `input_tokens_details.cached_tokens` is subtracted from `input_tokens` (double-billing otherwise).
**How to apply:** any card adding or changing an LLM/SDK provider; list the `.d.ts` files read in the evidence table.

Full-suite runs overlapping another agent's edits or test run give phantom failures.
**Why:** my first full run on this card reported 1 failed file while the author committed a follow-up
(3889bf6) mid-run; re-run on a stable tree with `pgrep -fl vitest` empty passed. Filtering with
`grep -E "FAIL |Test Files|Tests  "` on a saved log survives the noisy stderr; `tail` alone loses the FAIL line.
**How to apply:** before the full suite, `git status --short` + `pgrep -fl vitest`; save the log to /tmp and grep it.

The guard-bash hook blocks a single Bash call that chains many commands ("too many scripts"); split reads
into separate parallel calls. Memory lives at `/Users/bekbolsun/invai/.claude/agent-memory/reviewer/`
(workspace root), not inside a repo.
- 2026-10-03 T-27-1: for image providers, confirm `secret()`-trimmed blank keys fall to the mock, and check failed-but-billed (timeout) calls still record spend; the `fetch`-stub form inspection (mask/base bytes, `n`, no `user`) is the body proof.

- 2026-10-12 T-37-2: probing a paid-run guard (scene trial runner) safely: set OPENAI_BASE_URL and IMAGING_URL to dead ports in the process so even a guard bug can't spend. Mock scene runs count toward the per-shop daily image cap (30); raise IMAGE_GEN_DAILY_CAP_PER_SHOP in the process for a free mock run.
- 2026-10-12 T-38-2: verifying a paid scene trial without spending: group ai_jobs by photo_compositions.set_id (control rows have entity_id null, input->>'prompt'), join photo_images for per-kind pass counts, re-run scene_calibrate.py via `uv run` in invai-imaging on the /tmp trial folders, and `shasum` the copied mask PNGs to match the logged hash. Runner env/--yes-paid refusals live in main() untested; mutate guard.ts/control.ts in a git-archive copy instead.
- 2026-10-13 T-45-2: backend vitest has fileParallelism:false, so shared Valkey day-key delta asserts (platform spend) can't race other files; image tests are safe to run with .env (getImageProvider returns the mock in tests, stubs pass their own client with maxRetries:0).
