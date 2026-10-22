---
name: redis-db-guard-review-checks
description: Valkey DB-number guards and claim clean-up reviews; ioredis ?db= query bypass, descriptor-registry check, marker mutant (T-49-3)
metadata:
  type: feedback
---
2026-10-13 T-49-3: a REDIS_URL DB guard that parses only the path misses ioredis's `?db=N` query (parseURL takes `db` from the query string when path is empty or `/`). Probe: tsx script importing env.ts, then `new Redis(env.REDIS_URL,{lazyConnect:true}).options.db`.
**Why:** the guard boots, then ioredis selects the reserved DB.
**How to apply:** whenever a guard keys on a Redis/DB URL, try `?db=` and `/?db=`; check that "the registry still holds our token" uses the fixed registry DB/prefix and not descriptor fields (a test-prefix descriptor emptied a real DB on a throwaway valkey); mutate the test-only env marker into the runtime path (it survived). Throwaway: `docker run -d --rm --name X -p 127.0.0.1:6391:6379 valkey/valkey:8`, .env REDIS_URL rewritten in the archive copy; zsh: use a shell function, not `V="docker exec ..."`.
2026-10-13 T-49-3 r2: env-boot subprocess tests time out (30 s) under machine load; a mutant run with timeouts is still valid if the intended assertion fails, but re-run base to prove the timeouts are environmental. Check the throwaway DB 0 dbsize after a base run to prove test helpers stay out of DB 0.
