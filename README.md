# InvAI workspace

InvAI is one platform for DTF t-shirt shops that sell on Etsy, Amazon, Shopify, TikTok Shop and Walmart: AI listings, one order queue, automatic gang sheets, blank inventory, scan-checked production, labels and profit.

This folder holds one Git repository per part. Clone them all side by side.

| Repo | What it is | Stack |
| --- | --- | --- |
| [invai-docs](invai-docs) | Research, concept, architecture, tool stack, cost model | Markdown, Python |
| [invai-contracts](invai-contracts) | Shared API contract, schemas, order states, events (`@invai/contracts`) | TypeScript, Zod, oRPC |
| [invai-ui](invai-ui) | Shared components, theme, English/Spanish strings (`@invai/ui`) | React, shadcn/ui, Tailwind |
| [invai-backend](invai-backend) | API server + background workers, database, integrations, AI gateway | Node 24, Hono, oRPC, Drizzle, BullMQ, Better Auth |
| [invai-imaging](invai-imaging) | Rendering, gang-sheet nesting and composing, print checks, mockups | Python, FastAPI, pyvips, rectpack |
| [invai-web](invai-web) | Dashboard for owners, office staff, designers and DTF vendors | Vite, React, TanStack |
| [invai-floor](invai-floor) | Tablet app for pick/press/QC/pack stations | Vite PWA, Dexie |
| [invai-infra](invai-infra) | AWS (SST) and local Docker services | SST, Docker Compose |

## How they depend on each other

```mermaid
flowchart LR
  C[invai-contracts] --> B[invai-backend]
  C --> W[invai-web]
  C --> F[invai-floor]
  U[invai-ui] --> W
  U --> F
  B -- HTTP + BullMQ --> I[invai-imaging]
  X[invai-infra] -. deploys .-> B
  X -.-> I
  X -.-> W
  X -.-> F
```

- **Shared packages** (`@invai/contracts`, `@invai/ui`) are linked locally with `link:../<repo>`. Later, CI publishes them to GitHub Packages and consumers switch to version ranges.
- **Change order for a new feature:** contracts → backend → web/floor. A contract change that breaks consumers must be updated in all of them the same day.

## Run everything locally

One command, from `invai-infra`:

```
cd invai-infra && pnpm install && pnpm dev:all
```

`pnpm dev:all` (`invai-infra/scripts/dev.sh`) sets up Node 24's `PATH` itself, starts local
infra (Postgres + pgvector, Valkey, MinIO, Mailpit) and waits for it to be healthy, runs
`invai-backend`'s `db:migrate` and `db:seed` (seeding is skipped with a warning, not a failure,
if the demo shop already exists), then starts `api`, `worker`, `imaging`, `web` and `floor`
together with prefixed, color-coded logs (installing each repo's dependencies first if
missing). Ctrl-C stops the five app processes; infra is left running. See
`invai-infra/README.md` for `pnpm stop` / `pnpm reset-db`, the `full` Docker Compose profile
(builds every app as a container, closer to production), and the AWS (SST) setup.

Equivalent by hand, if you want each piece in its own terminal:

```
cd invai-infra && pnpm install && pnpm local:up
cd ../invai-contracts && pnpm install
cd ../invai-ui && pnpm install
cd ../invai-backend && cp .env.example .env && pnpm install && pnpm db:migrate && pnpm db:seed
cd ../invai-backend && pnpm dev:api                       # :3000
cd ../invai-backend && pnpm dev:worker                    # second terminal
cd ../invai-imaging && uv sync && uv run uvicorn app.main:app --port 8000
cd ../invai-web && cp .env.example .env && pnpm install && pnpm dev     # :5173
cd ../invai-floor && cp .env.example .env && pnpm install && pnpm dev   # :5174
```

`pnpm db:seed` creates one demo shop, "Desert Bloom Tees", with about 300 orders and everything
else described below. Run it once per fresh database (`pnpm db:reset && pnpm db:migrate && pnpm
db:seed` to start over). It writes `invai-backend/seed-output.json` with the same logins, PINs
and station token printed below, plus generated ids.

## URLs and ports

| Service | URL | Notes |
| --- | --- | --- |
| Web dashboard | http://localhost:5173 | Owners, office, designers, vendors |
| Floor PWA | http://localhost:5174 | Production tablets |
| API | http://localhost:3000 | oRPC + REST + webhooks + SSE; `/health` |
| Imaging | http://localhost:8000 | Internal; called by the API/worker, not the browser |
| Postgres | localhost:5432 | `invai_app`/`invai` (app, RLS), `invai`/`invai` (owner/migrations) |
| Redis (Valkey) | localhost:6379 | Queues, rate limits, floor token cache |
| MinIO (S3) | http://localhost:9000 | Console on :9001, `invai`/`invai-secret` |
| Mailpit | http://localhost:8025 | Catches vendor/invite emails sent locally (SMTP on :1025) |

Port 54322 belongs to another project's Supabase on this machine — leave it alone.

## Demo shop: Desert Bloom Tees

One seeded shop plus a DTF vendor org, for demos and manual testing. Every shop login uses the
same password; floor stations use a 4-digit PIN instead.

| Role | Email | Password | PIN |
| --- | --- | --- | --- |
| Owner | owner@desertbloom.test | demo1234! | 1111 |
| Admin | admin@desertbloom.test | demo1234! | 1122 |
| Office | office@desertbloom.test | demo1234! | 1133 |
| Designer | designer@desertbloom.test | demo1234! | 1144 |
| Presser | presser@desertbloom.test | demo1234! | 1155 |
| Packer | packer@desertbloom.test | demo1234! | 1166 |
| Receiver | receiver@desertbloom.test | demo1234! | 1177 |
| Presser (2nd) | luis@desertbloom.test | demo1234! | 1188 |
| Vendor (Sun City DTF) | vendor@suncitydtf.test | demo1234! | — |

A PIN logs a staff member into whichever tablet station they're standing at — it isn't tied to
one station. A tablet itself is paired once with a station token: sign in as the owner, go to
**Settings → Stations**, and click **Pair tablet** next to a station to get a QR code and a
copyable token (shown once; re-pairing issues a new one). See
[`invai-docs/build/demo-guide.md`](invai-docs/build/demo-guide.md) for the full click-by-click
walkthrough.

## Where the docs live

| Doc | Covers |
| --- | --- |
| [invai-docs/00-platform-concept.md](invai-docs/00-platform-concept.md) | Product concept, target customer, pricing |
| [invai-docs/architecture.md](invai-docs/architecture.md) | Original system design (source of truth going in) |
| [invai-docs/build/v1-plan.md](invai-docs/build/v1-plan.md) | The v1 build plan: scope, decisions, ownership, cross-service specs |
| [invai-docs/build/architecture-as-built.md](invai-docs/build/architecture-as-built.md) | What actually got built, and how it differs from `architecture.md` |
| [invai-docs/build/demo-guide.md](invai-docs/build/demo-guide.md) | A 15-minute click-by-click pilot demo |
| [invai-docs/build/runbook.md](invai-docs/build/runbook.md) | Operating the platform: setup, env vars, mock-to-real switches, troubleshooting, deploying |
| [invai-docs/security/v1-review.md](invai-docs/security/v1-review.md) | Security review findings and fixes |
| Each repo's own `README.md` | Commands, environment variables and endpoints for that repo |
