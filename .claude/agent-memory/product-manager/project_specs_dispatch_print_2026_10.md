---
name: specs-dispatch-print-2026-10
description: T-40-4 wrote ready specs for B-143 dispatch-scan guard and B-380 print-file checks; additive-contract choices and A11 line corrections
metadata:
  type: project
---

Specs `specs/dispatch-scan-guard.md` and `specs/print-file-checks.md` written 2026-10-12 (wave 40), status ready, reviews pending.

- B-143 uses a new alert message code but reuses `order_at_risk`/`order_overdue` kinds; the web `ALERT_LINE_BUILDERS` is a Partial Record, so an appended code does not break typecheck (architect A11 said it would). Pickup cutoff is a new shop setting, open for the owner.
- B-380 maps every new QA code to the existing `artwork_qa_failed` flag to avoid breaking the web `Record<FlagCode>`; imaging client strips unknown keys, so overlay regions need a client change.
- **Why:** both rows had no pilot evidence (customers/ empty). **How to apply:** when a pilot gives a ticket, update the evidence sections and the thresholds ([3P] starting values).
