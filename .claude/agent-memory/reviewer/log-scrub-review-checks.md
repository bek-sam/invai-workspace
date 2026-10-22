---
name: log-scrub-review-checks
description: Checks for log redaction / stored-error scrub / key-ring message cards (T-33-3): base-archive + mutation batch script, tsx probe needs .mts + symlinked node_modules, residual module writers of jobs.error
metadata:
  type: project
---

2026-10-10 T-33-3 (S-66..S-69, B-325): one bash script that git-archives origin/main (+ new test files) and 4f18840 copies, applies perl mutations and runs direct `./node_modules/.bin/vitest` per copy ran all 6 proofs in one call (~2 min); the base log's "prevents N Vite servers from exiting" line is the B-338 close-timeout symptom, useful as before/after evidence.

**Why:** reviewers must prove new tests red by mutation; a scratchpad tsx probe fails as `.ts` (top-level await → cjs) and without a `node_modules` symlink in the scratch dir.

**How to apply:** for redact/scrub cards also grep `updateJobRow(.*error` and `error: err.message` in `src/modules` — module writers of `jobs.error`/`photo_pushes.error` stay raw when the card scopes only the worker (file as a follow-up, non-blocking). Check `PII_KEYS` additions (e.g. `params`) against existing log call keys so AC "no lost fields" holds.

2026-10-10 T-35-3 (B-353/B-354 stored errors): `upstream()` interpolates provider detail into the ORPCError message, so any helper that keeps oRPC messages must special-case UPSTREAM_FAILED; verify by listing every `new ORPCError`/`conflict(` message reachable from the site (grep lines that don't end in a literal). Mutating that branch reds only the batch test (push-path test throws a plain Error); shopify-live acceptance covers the oRPC push path.

- 2026-10-13 T-49-4: per-field allowlist scrubs (name/code/responseCode) need one mutant per field; raw `e.name` survived because tests only grep the literal address. Ask for a generic `not.toContain("@")` on captured lines. Shared tree may fail tests from others WIP (env.ts) — run in worktree.
- 2026-10-13 T-50-1: for a scrubbed rethrow, also mutate `{ cause: err }` and message-append; check the rethrown error's downstream log sites (deliver.ts errorData) are in a test. Builder slice/regex deviations: mutate the slice off and confirm the vocab test goes red.
