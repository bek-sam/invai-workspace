---
name: feedback-copy-vs-existing-e2e
description: New UI copy containing a word an existing e2e test substring-matches (e.g. "Sample") can silently turn a passing locator into a strict-mode failure
metadata:
  type: feedback
---

Adding a new always-visible string containing a word an earlier wave's e2e test already
substring-matches (`page.getByText("Sample", {exact:false})`) turns a previously-unique locator
into a strict-mode violation, even though neither the new copy nor the old test did anything
"wrong" in isolation. Caught on T-27-5: the new "Sample scenes: ..." note (phase B, always visible
next to the existing wave-26 "Sample analysis" badge) broke `e2e/listing-photos.spec.ts`
(qa-engineer-owned, can't be edited).

**Why:** `pnpm e2e <touched spec>` is cheap to run before reporting and catches this class of bug
that typecheck/lint/unit tests never will — a generic substring locator written before your
feature existed has no way to know about it.

**How to apply:** when a card's card verification list doesn't explicitly say to run the area's
e2e spec but one exists and touches a screen you're adding visible text to, run it anyway before
reporting. If it breaks on a locator ambiguity caused by your new copy, prefer a scoping condition
in your own component (e.g. only show the note once the user has actually engaged with the
feature) over asking qa-engineer to loosen their locator — keeps the existing test's intent
(`respect-ownership`: never touch `e2e/**` yourself) while still shipping the copy the card asked
for.
