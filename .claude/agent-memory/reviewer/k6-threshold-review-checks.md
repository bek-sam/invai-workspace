---
name: k6-threshold-review-checks
description: k6 load-script review checks - empty Trend passes its threshold, inspect needs creds mounted at the default path, early-return paths hide failures (T-55-3 p2)
metadata:
  type: feedback
---
k6 1.3.0: a Trend threshold with zero samples passes (p95=0s, exit 0). Any script that only adds a sample on success (early return on 4xx/429, poll loop that gives up, failed job timed as done) has a threshold that cannot fail.
**Why:** T-55-3 phase 2 label-batch.k6.js reported PASS-capable even with 0 labels bought (ship-from seed gap).
**How to apply:** for each k6 script, walk every non-success path and check it lands in a thresholded metric; run `docker run --rm -v creds.json:/creds.json:ro -v <load>:/s -w /s grafana/k6:1.3.0 inspect <script>` (inspect ignores docker -e env, so mount the fake creds at the script's default path) to list executors and thresholds.

2026-10-14 T-55-3 r2: stub proof recipe that worked: node http stub on 0.0.0.0:31xx with a mode argv, scripts from `git show <sha>:path` into /tmp, `docker run --rm --add-host=host.docker.internal:host-gateway -e BASE_URL=... -e COOKIE=c=1` (run honours -e), creds mounted at /creds.json; a 404 poll covers the poll-limit path (~2 min). Threshold failure = exit 99. Run `wc -l` on the review before the first commit.

2026-10-14 T-56-5 p2: same gap recurs on rate-limit storms (no scan_429 threshold, 429 counts as non5xx pass); trace numbers from summary JSON with a python one-liner; corroborate DB-only counts (labels) via distinct push-tracking jobIds in worker.log.
