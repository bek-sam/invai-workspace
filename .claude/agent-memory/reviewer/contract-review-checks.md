---
name: contract-review-checks
description: Fast, proven checks for reviewing invai-contracts cards (permission walk, consumer typecheck, fail-on-base, zsh echo trap)
metadata:
  type: feedback
---

Checks that worked for contract cards (2026-09-27 T-19-1):
- Walk procedures from the backend's link: `cd invai-backend && node --import tsx -e 'import("@invai/contracts").then(m=>...listProcedures(m.contract)... m.PROCEDURE_PERMISSIONS[p.path])'` prints method, path and permission per procedure. Use it to verify the README count and the permission matrix.
- web, floor and backend `node_modules/@invai/contracts` are symlinks to the local repo, so consumer `pnpm typecheck` reflects the uncommitted or new contract directly.
- Appending a value to `ALERT_KINDS` breaks web `alertKindLabel` (an exhaustive switch, TS2366); check wave.md for a grant before blocking.
- Version pinning: only the newest wave's test pins `CONTRACT_VERSION` exactly; older tests use `isContractVersionAtLeast`. That is not a weakening.
- 2026-10-02 T-26-1: a domain-level `BAD_REQUEST` with required `data` is safe: oRPC `validateORPCError` (`@orpc/contract/dist/shared/contract.*.mjs`) turns input-validation BAD_REQUESTs into `defined:false`, not a 500. Note it for the web consumer.
- zsh: `echo ====` fails ("= not found", equals expansion) and aborts `;`-chained cats. Use `echo '----'`.

**Why:** saved time and avoided a false "missing file" read.
**How to apply:** on any `invai-contracts` review.

- 2026-10-09 T-28-4: for "codes from the contract" ACs, grep the consumer for raw `"CODE"` literals outside the satisfies-checked constants (`grep -rn "\"CODE\"" src`); found 2 unchecked compares the build would not catch.
- 2026-10-12 T-42-3: when the card expects a red backend window, re-check backend typecheck at review time; the follow-on backend card may already have closed it (note "not reproducible", don't block).
