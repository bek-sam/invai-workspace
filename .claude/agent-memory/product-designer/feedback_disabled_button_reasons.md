---
name: feedback-disabled-button-reasons
description: Never accept a disabled-button reason conveyed only via title/tooltip; invai-ui Button has pointer-events-none when disabled.
metadata:
  type: feedback
---

Blocking a disabled button's explanatory text in a `title` attribute is never acceptable in this kit.

**Why:** `invai-ui/src/components/button.tsx` applies `disabled:pointer-events-none` to every Button variant, which suppresses the native tooltip entirely — mouse, keyboard and screen-reader users can never see it (found in T-26-5 r1, fixed in r2 by rendering the reason as visible text next to the button, same pattern as `photos.needsApproval`).

**How to apply:** When reviewing any screen with a disabled action that has a reason (credits short, missing approval, permission denied), check the reason renders as visible DOM text, not a `title`/tooltip-only attribute.
