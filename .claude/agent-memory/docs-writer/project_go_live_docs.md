---
name: go-live-docs-facts
description: Non-obvious facts for the go-live checklist and runbook section 8 (T-33-1)
metadata:
  type: project
---

Only the `demo` stage allows mock providers; staging and production fail the deploy on any unset secret and the API refuses to start without the provider keys. A card or doc that says "mock stays until a key is set" is wrong for those stages.

**Why:** `providerKey` in `invai-infra/sst.config.ts` gives a blank default only when the stage is `demo`; `ALLOW_MOCKS` follows the same flag.

**How to apply:** when writing deploy docs, say the first no-key deploy is `demo`, which CI cannot run (workflow inputs are staging and production only). Re-grep secret names in `sst.config.ts` before each edit. In this repo macOS sed needs `-i ''`; use python for edits.
