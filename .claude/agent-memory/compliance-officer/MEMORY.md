# Compliance officer memory

- [Privacy/retention code already built](privacy-retention-code-built.md) — wave 12 T-12-4 built tenant export/deletion and 18-month redaction; research 12 §2.7 is stale, code is truth.
- [Shopify GDPR webhooks already live](shopify-gdpr-webhooks-live.md) — all 3 compliance webhooks built and tested, useful evidence for DPA/privacy drafts.
- [Sub-processor facts as of 2026-09-28](subprocessor-facts-2026-09.md) — no error-tracking/analytics tool in code, email provider undecided (OI-13), AWS KMS provisioned but unused.
- [Partial staging with git apply --cached](git-apply-cached-partial-staging.md) — how to commit only my hunk in a shared file another agent also edited in the working tree.
- [Marketplace official pages unreachable](marketplace-pages-unreachable.md) — Amazon/Etsy/Walmart/TikTok help pages block WebFetch; use WebSearch, tag [3P].
- [T-26-2 Amazon/Etsy findings](t-26-2-amazon-etsy-findings.md) — Amazon apparel main image needs on-model (flag for wave 27); Etsy's 20-photo cap is current (raised Aug 2025).
- [T-27-3 disclosure invariants](t-27-3-disclosure-invariants.md) — approved; XMP/Etsy disclosure logic verified correct; zip README is channel-generic (minor gap); Amazon on-model check still open in imaging.
- [T-44-4 first watch](t-44-4-first-watch.md) — 2026-10 watch files, readable sources, Amazon DPP 2026-08-25 change
- [Etsy/Wayback blocked 2026-10](etsy-wayback-offline-2026-10.md) — B-412 unverified; retry Wayback with curl; file retention 30+7
- [T-48-1 legal sync](t-48-1-legal-sync.md) — ES/EN privacy+DPA synced; pending tags, buyerPii encryption correction, stale export-zip gap
- 2026-10-13 T-51-3: legal drafts now cite file + function only (no file:line); export zips 7 d (decision 0033), buyer_pii encrypts name/email/phone/company/street1/street2 only; "39 days" became 37 (30+7)
- 2026-10-13 T-51-3: `ai/pii.ts` ZIP pattern is ZIP+4 only, but privacy/subprocessors say "ZIP codes" stripped; flagged to ai-engineer, not edited
- 2026-10-13 T-52-1 B: privacy/subprocessors AI-scrub wording now 'common forms' (phones intl+MX, 5-digit ZIP not scrubbed); dpa.md still says 'stripped' (suggest same wording)
- 2026-10-14 T-53-4: legal drafts synced to pii.ts cde9926 (kinds named, 'US-style', images/tool results not scrubbed); S-93 forms still open, drafts keep 'not every way'; header-comment quote 'never reaches the model' removed from privacy evidence
