---
name: stored-error-i18n-review-checks
description: Reviewing web translation of backend stored error sentences; trace every storedError caller to find display sites the author skipped
metadata:
  type: feedback
---
When a card translates the backend's fixed stored-error sentences in the web, grep every caller of `storedError(` and `storedProviderError(` in invai-backend. Each caller is a producer, and its output can reach a web display site the author excluded "as a different producer". In T-39-5 the reason for skipping shipping.tsx:210 was wrong: batch.ts:305 writes storedError text to the job row.

**Why:** an author's reason for leaving a site out is a claim, and only tracing the producers shows whether it holds.

**How to apply:**
- Compare each mapped template byte-for-byte with its producer line.
- Run mutants on: the key mapping, a code-only match, case folding, a dropped name, and the regex anchors. The `$` anchor survived in T-39-5.
- invai-web `pnpm build` needs VITE_API_URL set (an old vite.config rule), so set it before calling the build red.
- A mutant loop of about 6 vitest runs can pass the 300 s limit. Set the timeout to 600000 ms.

2026-10-14 T-57-5: mapping inside errorInfo also reaches ErrorState (rates dialog) and the MutationCache toast; check copy against the screen's own es title (es "Ajustes de envío" vs "configuración de envíos"). vitest in invai-web swallows console.log: probe by appendFileSync to a /tmp file.
