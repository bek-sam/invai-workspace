---
name: project-wave53-plan-review
description: Wave 53 scope review 2026-10-14; approved with P1-P5; T-53-5 must add customer-success + data-analyst reviewers
metadata:
  type: project
---
Review at `invai-docs/waves/53/reviews/plan-pm-r1.md`. Cards T-53-1..4 are always-in-scope security/bug/compliance; T-53-5 is my spec card for B-34 and B-49 (P2, spec only).
**Why:** write-spec needs product-designer (or n/a), qa, customer-success reviews; B-49 touches data-analyst's metric definitions.
**How to apply:** when writing the specs, cap confidence at 2 (no pilot data), describe the seed profile as behavior not a variable name, mark "blocked: definitions" if queries lack a definition. addNote permission: restrict only if no floor consumer. Legal "evidence line" is `legal/privacy.md:63`, not dpa.md.
