---
name: deploy-role-account-boundary
description: OIDC deploy-role reviews - separate roles in one AWS account with admin are no boundary; env-rule tags match name not commit
metadata:
  type: project
---

2026-10-10 T-34-1: separate GitHub OIDC roles (non-prod vs production) give no protection when both have admin in ONE AWS account: the non-prod role (no reviewer) can read/change production or rewrite the production role's trust. Checklist text claiming "production approval is the only brake" is then false (S-70).

**Why:** environment-based `sub` doesn't encode the ref; the brake is the environment rule + reviewer, and admin in a shared account sidesteps it.

**How to apply:** in any deploy-identity review, check the account boundary and permission policy, not only trust subjects. Also: env deployment rules for `v*` tags match the tag name, not whether the commit is on main (suggest a tag ruleset). Related: [[sst-transform-iam-review]].
