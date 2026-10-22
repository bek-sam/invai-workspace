# architect memory

Seeded 2026-09-26 from `team/lessons.md` (T-16-3); every line below is a row there. Add your own entries under "Learned on cards": date, card, what you learned. No PII or secrets.

## Lessons that apply to you
- 2026-09-26 W8: Never `git stash`, `reset` or `checkout --` in a shared tree; compare in your own worktree at the base commit.
- 2026-09-26 W8: Don't push. Only the tech lead pushes, after the gate (a builder once pushed 44 ungated commits).
- 2026-09-25 W3: Shared files: stage only your hunks (`git add -p` / `git apply --cached`), check `git diff --cached`, then commit.
- 2026-09-24 W2: Kill only PIDs you started (`lsof -ti :<your port>`); never `pkill`/`killall`.
- 2026-09-25 W6/7: Never run `pnpm` inside a worktree; call `node_modules/.bin/*` directly. Never re-link shared `node_modules`.
- 2026-09-25 W3: Poll long jobs inside your turn with short sleeps; don't end your turn to wait.
- 2026-09-24 v1: Check the installed library API in `node_modules` before writing code (oRPC 1.15, drizzle 0.45, Zod 4, TS 7, Better Auth 1.7 are newer than training data).
- 2026-09-26 W7: A `db/schema` change ships with its generated migration in the same commit, and you run the backend tests, not only typecheck (68 tests broke once).

## Learned on cards
- [T-13-2 tooling not built](project_t13_2_not_built.md) — the version-check script/CI gate cards reference doesn't exist; verify before relying on it.
- [Contract version bump convention](feedback_contract_version_bump_convention.md) — bump minor (never patch) on 0.x, breaking or additive alike; only touch FLOOR_COMPAT_BASELINE for floor-facing shape changes.
- [Sample workspace and global tables](project_sample_workspace_and_global_tables.md) — `companies.demo` is not the sample test; global tables write via withSystem; `.list` must paginate (wave 18 plan review)
- [Market module boundaries](project_market_module_boundaries.md) — T-18-3's `deps.ts` funnel pattern and the asOf normalize-on-write/serialize-on-read seam; a good template for future cross-module reviews.
- [Contract permission and consumer gotchas](project_contract_permission_and_consumer_gotchas.md) — `org.read` = any member; OWNER_ONLY perms; web `keysForEvent` needs a case per new event; a stub per touched namespace (wave 19 plan review)
- [Wave 22-25 plan review findings](project_wave22_25_plan_review_findings.md) — field-name collisions across schema types, scan-never-throws applies to new mismatch cases, same-file split-by-hunk ownership needs a "committed not generated" gate, feature state can belong to a module the card doesn't own, `CREATE INDEX CONCURRENTLY` can't run in `db:migrate`, "traces through X" cards can silently need another repo's owner (2026-09-28, waves 22/24/25 plan review).
- [Gated contract commits](project_gated_contract_commits.md) — backend keeps a type mirror of `REPRINT_REASONS` and `fees.test.ts` pins `CHANNEL_RULES` defaults; commit such items separately, export patches, revert on main so the shared working copy stays green (T-22-1).
- [Timeline reason not structured](project_timeline_reason_not_structured.md) — `from`/`to` on `TimelineEntry` are typed, `reason` is only baked into the free-text `message`; a card claiming "no contract change" to translate a reason needs checking (P2 plan review, T-P2-4).
- [Rate-bucket misnamed reads](project_rate_bucket_misnamed_reads.md) — ~12 `*.read`-permission procedures actually write (alerts, today, digest, market.vote, exports); don't classify by permission name alone (P3 plan review, T-P3-1).
- [Tracking is webhook-first](project_tracking_is_webhook_first.md) — daily 3+ day poll only, one platform EasyPost account; T-40-4 tracker-health ruling R1; resolveStale needs keep
- [Tracker poll budget](project_tracker_poll_budget.md) — global 5/s EasyPost tracker bucket; dispatch re-poll 6h/3d/10 per pass (w47)
- [Card notes archive](project_card_notes_archive.md) — 70+ dated notes (W18-W52): enum-append breaks, env/Valkey map, purge, imaging, gate; grep it
- Enum appends break exhaustive maps: web alertKindLabel, ALERT_LINE_BUILDERS, digestActionText; backend router/schema mirrors. Grep before ruling.
- Valkey DB map: 0 dev, 1-8 harness claims, 9 gate, 10-14 pins, 15 registry; env.ts reads at import, loadEnvFile never overwrites set vars.
- 2026-10-14 W53: vitest/tsconfig/biome cover only `src/**`; tests for `evals/**` code must live under `src/` (e.g. src/ai) or they never run.
- 2026-10-14 W53: stripPii prototype in /tmp before ruling caught 2 real defects (a+ test conflict, phone trim eating a day-first date); keep doing it.
- 2026-10-14 W53: evals reach Valkey (breaker spend keys) but enqueue nothing; scratch DB `invai_evals_<ts>_<pid>`, Valkey DB 14 ruled for evals.
- 2026-10-14 W54: READ ONLY tx still allows set_config (tenant switch) and temp-table DML; SET READ WRITE after a query = 25001. `companies` has no RLS (app role reads all).
- 2026-10-14 W54: ignores.py has no fingerprint; commit-pinned gitleaks entries never cover the tree scan. Base stripPii already leaks digit-glued phones (`.`,`/`,`_`).
- 2026-10-14 W54: importing seed/builder.ts or anything reaching lib/queues opens Valkey at import; a seed guard must run before a dynamic import.
- 2026-10-14 W55: per-company rate buckets (lib/ratelimit.ts:94-96: auth 20, reads 300, writes 120 /min; scan = writes) cap any k6 storm; read them before ruling a load test.
- 2026-10-14 W55: tool-call text turns `\uXXXX` into raw chars (U+2028 broke a regex literal); write escapes via python `\\u` and check with od -c.
- 2026-10-14 W55: stripPii perf is ~1.4 ms/200 KB; each extra full-text regex pass costs ~0.1-0.4 ms, so fold new nets into one callback pass to stay under +25%.
- 2026-10-14 W56: plan tests on small tables need seqscan+bitmapscan+sort+incremental_sort all off (seqscan alone still Bitmap+Sort); drizzle keyset OR-form is a Filter, row form `(a,id) > (v,c)` is an Index Cond.
- 2026-10-14 W56: floor 429 = outbox keeps pending, retries after Retry-After (1-60 s); tablets refetch production.queue per realtime event, so `reads` is the next floor limit (k6 doesn't model it).
- 2026-10-14 W56: scan bucket ruled: tb:scans:{c} 600 cap/15 per s, tb:scans:{c}:{station} 60/1 per s; floor sessions only, station from context; user-session scans stay writes.
- 2026-10-14 W57: PG attribute notation calls functions with no `(`: `('q'::text).ts_stat`, `x.arr[1].ts_stat` run ts_stat; any "name(" SQL allow-list must also refuse `.` after `)`/`]`.
- 2026-10-14 W57: REVOKE EXECUTE on pg_catalog funcs as non-owner = WARNING no-op (RDS master can't); PUBLIC grant beats per-role fixes. Privilege layer for S-97 ruled infeasible.
- 2026-10-14 W57: every scan publishes 3+ events on `company:{id}` to all tablets; floor trailing 400 ms debounce starves at 6.7 ev/s and Poisson gives ~556 reads/min at 20 tablets (> reads 300).
