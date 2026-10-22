---
name: floor-keyboard-focus-review-checks
description: Reviewing floor a11y focus changes (tabIndex on scrolling lists) without breaking the wedge scanner; mutations that prove the scan-path test
metadata:
  type: feedback
---
2026-10-10 T-33-4: a focusable list on a floor station must not take scans or let a stray Enter press a row.
- `src/scanner/useWedgeScanner.ts` `isEditable` skips only INPUT/TEXTAREA/SELECT/contentEditable; confirm `git diff -- src/scanner` is empty and grep `focus()` for new calls.
- Three mutations on a `git archive` copy (zsh script, cp .orig restore) all went red: list tabIndex 0→-1, a row's `tabIndex={-1}` removed, `isEditable` returning true for `UL`. The third proves the test guards the scan path, not just the attributes.
- Inside Radix dialogs a new `tabIndex 0` list becomes the auto-focus target (first tabbable); note it for the designer.

**Why:** the card's risk flag was scanner focus; attribute-only tests would pass even if the list swallowed scans.
**How to apply:** any floor card that adds tabIndex, focus or key handlers near station lists or dialogs.
