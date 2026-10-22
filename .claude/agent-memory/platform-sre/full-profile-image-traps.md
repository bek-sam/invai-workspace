---
name: full-profile-image-traps
description: Non-obvious traps found building the T-30-3 images and compose full profile
metadata:
  type: project
---

2026-10-10 T-30-3: (1) `ADD --checksum` writes 0600 root and `COPY --chmod` also hits the directory; `chmod 0444` in the stage, plain COPY, then test as the runtime uid (`node -e` alone does not read NODE_EXTRA_CA_CERTS). (2) Floor PIN and station hashes key off BETTER_AUTH_SECRET: a host seed must export the containers' value or the host `.env` leaks in ("PIN not recognized"). (3) The seed needs imaging `/sample-art` (IMAGING_DEV_ENDPOINTS=true, off in the image) and MOCK_CARRIER_TRANSIT_HOURS low. (4) web/floor Vite builds need contracts' and ui's own node_modules (zod, tw-animate-css). (5) zsh: `$i:t30` is a modifier, write `${i}:t30`.

**How to apply:** any new image or stack runner; verify as the runtime user and from a purged state (`full.sh down --purge` then `up`).
