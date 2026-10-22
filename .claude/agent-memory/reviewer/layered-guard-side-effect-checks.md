---
name: layered-guard-side-effect-checks
description: Row-snapshot tests miss guards whose only effect is an outside call (imaging/S3 overwrite); mutate each layer and probe the call count
metadata:
  type: feedback
---

When a re-delivery test proves "nothing changed" with a DB snapshot plus one spy, mutate each guard layer separately. A later layer (e.g. `recordRenders` filtering OPEN_IMAGE) keeps rows identical while an earlier dropped guard still calls imaging and overwrites stored files at a deterministic key.

**Why:** T-42-1 r1 (2026-10-12): `scenes.ts:158` OPEN_IMAGE filter removed, 30/30 green; a probe assertion on `photoSceneComposite` call count went red (4 vs 2).

**How to apply:** for any "re-run is inert" card, list every outside call on the path (provider, imaging base/composite, S3) and check each is asserted; add a probe assertion in the worktree to prove the mutant's real effect. Related: [[skip-rule-mutation-checks]].
