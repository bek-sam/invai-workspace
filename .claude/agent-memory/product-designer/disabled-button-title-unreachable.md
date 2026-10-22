---
name: disabled-button-title-unreachable
description: invai-ui Button applies disabled:pointer-events-none, so a title="reason" on a disabled button is never shown to anyone — check for this pattern whenever a card asks for "disabled with the reason".
metadata:
  type: feedback
---

`invai-ui/src/components/button.tsx`'s `buttonVariants` includes `disabled:pointer-events-none` on every variant. Any screen that puts the "why is this disabled" explanation in a `title` attribute on that disabled Button gets a tooltip that can **never** fire (pointer-events are off, so there's no hover event at all) — not for mouse users, not keyboard, not screen readers.

**Why:** found in T-26-5 (listing-photos Generate button, credits-short reason) — looked correct in code review of the JSX but is unreachable at runtime. Easy to miss because it typechecks and "looks" like a disabled-with-tooltip pattern used elsewhere in the app.

**How to apply:** whenever a card says a control is "disabled with the reason" or similar, grep the diff for `title={` next to a `disabled` Button/Checkbox from `@invai/ui` and check whether that control's disabled state sets `pointer-events-none` (Button does; Checkbox does not). If it does, the reason must be rendered as visible text near the control instead (the same screen's `photos.needsApproval` pattern is a good reference).
