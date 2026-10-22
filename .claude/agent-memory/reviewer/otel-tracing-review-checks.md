---
name: otel-tracing-review-checks
description: Reviewing OpenTelemetry/logging cards (T-32-5): dist off-probe via lsof, AC 2 live stack without dev:all, layered-scrub mutation survivors, import-time wiring untestable in-process
metadata:
  type: feedback
---
2026-10-10 T-32-5 (OTel traces + scoped logs, backend-foundation):
- Off-by-default proof: `pnpm build`, start `node --import ./dist/lib/telemetry.js dist/api/server.js` on :31xx in a zsh script, then `lsof -nP -p <pid> | grep -c ':4318'` and `grep -c '@opentelemetry'`; plus grep `dist/lib/telemetry.js` for static imports (only a dynamic `import(...)` may appear).
- Live AC 2 without `pnpm dev:all`: Jaeger `docker compose --profile observability up -d jaeger`, imaging `uv run uvicorn app.main:app --host 127.0.0.1 --port 8000`, api/worker `./node_modules/.bin/tsx --import ./src/lib/telemetry.ts src/...` (no `watch`, kills cleanly with `pkill -P`). Remove Jaeger with `stop jaeger` + `rm -f jaeger`; `--profile observability down` also removes the default-profile infra (`config --services` proves it).
- Tests pin a non-zero Valkey DB and `invai_test`, so mutation copies and a live dev stack can run at the same time.
- Mutation survivors to expect: (1) two redundant scrub layers (split/join + regex) each survive alone, both-off bites; probe the second layer directly with a tsx script; (2) anything evaluated at module import (`queues` built with `telemetryOption()`) can't be caught by a test that starts the SDK in `beforeAll`; only the live run proves it. Say so as optional, not blocking.
- `tracing.test.ts` style files (BullMQ Worker + OTel provider + http server) leave "close timed out after 10000ms" in vitest; rc stays 0; check whether it's only in runs that include the new file.
- The seed's ready items run out after ~3 four-item builds; the off-run script fails early with "no ready items" (not a defect; gate reseeds).

**Why:** three vacuous-looking results (survivor mutations, empty off-run, hang message) each needed a second probe to classify as non-blocking.
**How to apply:** any card touching `src/lib/log*.ts`, `tracing*.ts`, `telemetry.ts`, the relay/worker, or imaging `telemetry.py`.

2026-10-10 T-34-4 (deploy-time OTEL endpoint validator): probe WHATWG-vs-urllib3 differentials (`http://localhost:4318\@evil`, tab in host); both resolve localhost or fail closed. Api batch export needs ~5 s before SIGTERM (shutdown sent nothing after 1 request). Base-red for deploy-config.test.sh needs BACKEND_DIR pointing at the base Dockerfile (`git show <sha>^:Dockerfile`).

2026-10-10 T-35-5 (flushTracing on shutdown): module-level state in `lib/tracing.ts` must be one instance across the `--import` preload and the app; prove it in tsup dist (`grep -o 'from "[^"]*chunk' dist/api/server.js dist/worker/index.js dist/tracing-sdk-*.js`, same chunk). Contrast probe: base dist exports nothing at SIGTERM, new dist sends `POST /v1/traces` after it (listener on :43xx, one non-UNTRACED request like `/rpc/orders/list`).
