---
name: marketplace-pages-unreachable
description: Official Amazon/Etsy/Walmart help pages block WebFetch (sign-in redirect, 403, CAPTCHA) — use WebSearch aggregation and tag [3P]
metadata:
  type: reference
---

As of 2026-10-02, `WebFetch` on Amazon Seller Central help, Etsy help.etsy.com and
Walmart seller.walmart.com pages all fail: Amazon redirects to sign-in, Etsy returns 403,
Walmart serves a CAPTCHA page. TikTok partner.tiktokshop.com needs JS and also fails.
This matches what `research/10-marketplace-engineering-rules.md` already flags.

**How to apply:** don't retry WebFetch on these domains directly. Use `WebSearch` with
targeted queries instead (it surfaces third-party seller-tool blogs, which converge well
on current numbers but must be tagged `[3P]` in packets/reviews). Cross-check 2+
independent aggregator sources before trusting a specific number. See
[[t-26-2-amazon-etsy-findings]] for a worked example (T-26-2 review).
