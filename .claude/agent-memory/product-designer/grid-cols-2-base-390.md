---
name: grid-cols-2-base-390
description: invai-web screens often write "grid grid-cols-2 sm:grid-cols-3 lg:grid-cols-4" as the default grid pattern, which gives 2 columns at 390px — check this against any AC that asks for one column at phone width.
metadata:
  type: feedback
---

The common invai-web grid idiom is `grid-cols-2 sm:grid-cols-3 lg:grid-cols-4` with no `grid-cols-1` base. At 390px (below the `sm` 640px breakpoint) this always renders 2 columns, never 1.

**Why:** found in T-26-5 (listing-photos pick-design grid and results grid both use this exact class), where the card's AC explicitly said "grid becomes one column" at 390px. The author's own 390px screenshots showed 2 columns and nobody caught it before review — easy to miss because the pattern is copied from elsewhere in the codebase and "looks" responsive.

**How to apply:** when a spec/card says a grid should be one column at phone width, check the actual base Tailwind class (no breakpoint prefix) is `grid-cols-1`, not `grid-cols-2`. Don't trust that a grid "has breakpoints" means it collapses to one column — verify the base case specifically.
