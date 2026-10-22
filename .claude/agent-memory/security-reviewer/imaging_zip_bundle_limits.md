---
name: imaging-zip-bundle-limits
description: Imaging bundle/zip routes - check byte caps and declared-type download, not just item count and key scope
metadata:
  type: project
---
2026-10-02 T-26-2: `/photo/zip` had perfect key-scope and zip-slip handling but no per-item/total byte cap and raw (unchecked-type) downloads -> S-50 Medium. Proved cheaply with local storage (`STORAGE=local LOCAL_STORAGE_DIR=...`) and 25x20MB random files.
**Why:** count limits (max_length=500) look like bounds but don't bound disk.
**How to apply:** on any imaging route that fetches N keys, ask "max total bytes?" and "does it go through `_CheckedStorage`?". Pixel caps can be probed fast by restarting with `IMAGING_MAX_DECODE_PIXELS=200000`. Related [[imaging-key-trust-model]].
