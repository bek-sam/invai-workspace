---
name: cached-guard-direct-check
description: Reviewing a direct uncached check added beside a cached liveness guard - tests must warm the cache first or mutants survive (T-57-2)
metadata:
  type: feedback
---
2026-10-14 T-57-2: when a fix adds an uncached DB check next to a cached guard (`isStationTokenLive`, 30 s), each test must warm the cache with one allowed call and then change the row by a path that does not drop the cache (raw UPDATE, or `updateStation`), else the cached guard catches it and the "remove the direct check" mutant stays green (the author hit this on the revoke case). Also mutate each join predicate separately (active, revoked, pairing, tid) and swap in the base file: all should go red.
**Why:** layered guards hide each other ([[layered-guard-side-effect-checks]]).
**How to apply:** any per-process cache in auth/context paths; for bucket rules, also run the old test file against the mutant to prove a new case adds a catch.
