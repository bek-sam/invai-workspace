---
name: data-deletion-review-checks
description: Reviewing purge/redact/orphan-sweep jobs (buyer text, artwork, sheet print files): mutation loop on the delete job, probe the key-ownership and reference guards, which tenant mutations the tests cannot catch
metadata:
  type: feedback
---

For a purge/redact job, run four mutations in a scratch worktree and name which test each one turns red: (1) the item-state filter, (2) the clock condition, (3) the failed-delete skip, (4) `withTenant` -> `withSystem` in the job. Expect (4) to survive when the job groups ids per company first; say so as a note, not a block.

Probe key-ownership guards directly (one scratch test): a `{c}/artwork/` key shared by another item, a `{c}/design/` key, and another company's key on due units must all survive `redactBuyerText`, and the last owner's redact must delete the shared key.

For an orphan sweep (delete objects no row points at): mutate the min-age to "everything is old" and check the young-object test goes red; grep `objectKey(` across `src/modules` and every literal `${companyId}/<kind>/` prefix, then compare with the sweep's kinds and the reference-column list (schema-derived `*Key`/`*Keys` + the jsonb columns). Also check `forgetFiles`/`inArray` callers guard empty arrays.

**Why:** 2026-10-09 T-29-1: all four mutations plus the probe took ~6 minutes and were the only evidence beyond the author's tests for the "never delete art still in use" promise. 2026-10-10 T-30-1: the same loop (states filter, 2-day age, withSystem in `purgeSheetFiles`, failed-delete clears keys, S-59 guard removed) gave 5/5 red in ~4 minutes using one-line `sed -i ''` edits restored from a `cp` copy; the direct-call tenancy test (`purgeSheetFiles(a.c)`) is what catches mutation (4) there.

**How to apply:** any card touching `privacy/service.ts`, `privacy/print-files.ts`, `orders/jobs.ts purgeBuyerPii`/`purgePiiObjects`, or a job that deletes objects. Storage-first order inside one unit matters: check which key is deleted last (render should go last so a failed photo delete leaves a usable unit).

2026-10-10 T-31-5 (export-zip expiry + waiting-sheet cap report): the same loop as python3 exact-substring replaces (assert changed) in a detached worktree, one `-t` run per mutation with its own log and `grep -E '^\s+(×|✓)'` + first AssertionError line, gave 5/5 targeted reds in ~3 minutes (backstop guard, listing loop, cutoff -1 s, cap clock, exact exportKey check); the withTenant->withSystem swap survives when the select carries an explicit `eq(companyId)` and the job iterates an `only` list, so note it rather than block. For a two-clock expiry (row createdAt vs object LastModified) check the boundary test writes the row a minute before the object so only one clock decides.

2026-10-13 T-48-2 (lock + reference-check purge): besides removing the lock, mutate its ORDER (lock after `referencedKeys`): only the "purge starts while an upload holds the lock" two-connection test catches it. Check the reference-check ignore list (run's unit ids, `files`) by adding a table to it per mutant (design_files, item_artwork).
