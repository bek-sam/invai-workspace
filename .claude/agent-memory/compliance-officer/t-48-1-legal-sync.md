---
name: t-48-1-legal-sync
description: Facts from the wave 48 Spanish legal sync that the next legal card needs
metadata:
  type: project
---
2026-10-13 T-48-1 (commit 6cfd5d6 in invai-docs): ES privacy/DPA synced to EN; AC3 hand-uploaded-artwork sentence tagged `[pending T-48-2]` in 4 places (remove after T-48-2 approval).
- Draft says all buyerPii fields encrypted, but city/state/zip/country are plain text (orders.ts:276-285); rewrote evidence lines, flagged dpa.md:50 and Annex A "encrypted buyer_pii".
- Stale gap in EN+ES: export zips now expire at 7 days (decision 0033, privacy/export-retention.ts); drafts still say "no retention". terms.md/es citations still drifted (EN terms outside T-48-1 paths).
- Take privacy/service.ts line numbers from `git show HEAD:` while another agent edits the tree.
