---
name: floor-throttle-sibling-station-checks
description: Floor queue reload throttles/local removals - check every station call site, not just the ones the card names; server re-pick is not blocked
metadata:
  type: project
---

2026-10-14 T-57-4: a change to `invalidateQueues` timing (debounce -> 10 s throttle) also slows the reload in the stations the card did not name. PickStation picks `group.items[0]`, and the server matcher returns ok "Picked" (moveTo null) for an already-picked unit, so a stale list double-picks one unit. Press/QC/Pack are refused server-side (Pack: "no units left to pack").

**Why:** "the server check still blocks" is true for press/qc/pack but not for pick.
**How to apply:** grep every `invalidateQueues(` caller and ask "what does the next scan target while the list is stale". Probe it with a real-hook station test (mock only `../app/actions` submit + onAuthFailure and set `useApp` api.queue), and run it on head and on base files swapped in from `git show 0997119:<path>`.
