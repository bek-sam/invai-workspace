# Sourcing a Base Photo Set for Blank Garment Mockups (SaaS, Multi-Tenant)

**Research note on tool access:** This session's web-search budget was exhausted early in this task (shared session-wide quota), and most direct license-page fetches (Envato Elements, Creative Market, Placeit, Freepik, Fiverr, Canva/Smartmockups, Bella+Canvas, Comfort Colors) returned HTTP 403/404 or empty content, likely bot-blocking on legal/pricing pages. Findings below are limited to what was actually retrieved this session. Every unverified area is called out explicitly in that question's Gaps section rather than filled from memory, per the no-fabrication rule.

## Licensed mockup photo/PSD sources and SaaS/multi-tenant licensing terms

### Takeaway
Of the vendors named in the brief, only one — Dynamic Mockups — could be confirmed this session as explicitly selling API/SaaS-embeddable mockup access with a priced plan; its Enterprise tier is pitched directly at "white-label" multi-customer use. Printful's Mockup Generator API is confirmed to exist and be callable programmatically, but its license terms (whether it can be used for garments not fulfilled by Printful, and whether outputs can be shown to many different end-customers of a third-party SaaS) could not be retrieved. License-term pages for Envato Elements, Creative Market, Placeit, and Freepik Premium all failed to load this session (DNS/403/404), so the core licensing comparison the brief asked for is substantially a gap, not a finding.

### Cited Findings
- Dynamic Mockups offers API access on every plan tier, including the Free plan (watermarked exports) and Pro plan (clean exports), both billed at $0.051/credit for overage top-ups — [Dynamic Mockups pricing](https://www.dynamicmockups.com/pricing)
- Dynamic Mockups' Pro plan includes an "Embedded Product Editor" described as a "Mockup configurator in your website," and its Enterprise plan explicitly offers a "White-label Product Customizer," "Unlimited Product Customizers," and "Custom API integrations" — i.e., it is marketed for exactly the multi-tenant SaaS embedding use case in the brief — [Dynamic Mockups pricing](https://www.dynamicmockups.com/pricing)
- Dynamic Mockups credit costs vary by feature: a standard mockup export costs 1 credit, its "MockAnything AI" feature costs 5–15 credits, and "MotionMockups" video costs 40–160 credits; Pro plan included credits range from 300–3,600+/month depending on billing term — [Dynamic Mockups pricing](https://www.dynamicmockups.com/pricing)
- Printful's Mockup Generator API lets a caller "Create a mockup generation task," retrieve "product variant printfiles," and fetch the "Mockup generation task result" — i.e., mockups can be generated programmatically via API call rather than manually in a UI — [Printful developer docs](https://developers.printful.com/docs/#tag/Mockup-Generator-API)
- Printful's docs state that "endpoints that perform resource intensive operations (such as mockup generator)" are rate-limited below the standard 120 calls/minute ceiling, though the exact lower limit is not stated on the page retrieved — [Printful developer docs](https://developers.printful.com/docs/#tag/Mockup-Generator-API)

### Inferences
- Dynamic Mockups' Enterprise "white-label"/"unlimited Product Customizers" language indicates at least one vendor in this space has already built and priced a multi-tenant licensing model, which is the specific gap other stock-mockup marketplaces (built for single-designer, single-project licensing) typically don't address.
- Printful's API documentation not stating any usage restriction in the fetched page is not evidence that no restriction exists — Printful's business model (garment fulfillment, not stock photography) makes it plausible that the Mockup Generator API's commercial terms are tied to products fulfilled through Printful, which a SaaS platform like InvAI would need to confirm directly with Printful rather than assume free API browsing implies free-standing licensing.

### Gaps
- Could not retrieve Envato Elements' actual license-terms page (DNS resolution failure on the first URL tried, 403 on the Help Center redirect target) — the brief's core question of whether Elements' mockup license covers SaaS use with many end-customers/tenants is unanswered and needs a direct fetch from a different network/browser or a direct inquiry to Envato support.
- Could not retrieve Creative Market's Standard vs. Extended license comparison (the licensing page returned only nav/footer content, and the Help Center article returned 403) — whether either license permits SaaS multi-tenant use, and what "Extended" unlocks (e.g., resale rights, unlimited end products, SaaS/app use) is unverified.
- Could not retrieve Placeit's licensing terms (two URL guesses returned 404/403) — whether Placeit mockups can be used inside a third-party SaaS tool, and whether its subscription includes any API access, is unverified.
- Could not retrieve Freepik Premium/Premium+ license terms (two URL guesses returned 404/403) — Freepik's "resource" vs. "resource with multiple users" distinction (relevant to multi-tenant SaaS) could not be confirmed either way.
- No information was retrieved on Pixeden, Mockup World, individual Etsy sellers of Bella+Canvas/Comfort Colors mockup PSDs, or MockupShots — these did not get a search or fetch attempt before the search budget ran out, so this part of the brief (and whether any of these sellers offer "commercial/extended" licenses that name multi-tenant SaaS use) is entirely unresearched this session.
- Smartmockups' own domain (smartmockups.com) now 301-redirects to canva.com/mockups, suggesting the product has been absorbed into Canva's "Mockups" feature, but the target page returned 403 and this could not be confirmed with Canva's own pricing/license text, nor dated — flag as an unverified observation, not a confirmed fact.
- No price points for any of these stock-mockup sources (Envato Elements monthly subscription, Creative Market per-item or Extended-license price, Placeit monthly price, Freepik Premium price) were confirmed this session.

## Commissioning a photoshoot: costs, model releases, shot list, mockup prep, and custom-PSD services

### Takeaway
One general apparel/product photography studio (Soona) and one bulk photo-editing service (Pixelz) gave confirmed, dated 2026 per-image and subscription pricing, giving a partial real-world cost anchor; everything about model releases, the specific POD shot list (flat/ghost/on-model/lifestyle/close-up), how photographers build wrinkle/displacement maps for mockup-ready files, and Fiverr/Upwork custom-mockup-PSD rates is an unresearched gap this session because the WebSearch tool was unavailable for the whole remainder of the task and the few targeted fetches attempted (Fiverr category page) were blocked.

### Cited Findings
- Soona charges a flat **$39 per photo** across all its membership tiers, regardless of shot style (flat lay, on-model, or ghost mannequin aren't priced differently on the page) — [Soona pricing](https://soona.co/pricing)
- Soona's package structure: a "Studio Pass" costs a $149 booking fee plus $39/photo; a "Basic" membership is $13/month (billed annually) plus $39/photo; a "Standard" membership is $49/month (billed annually) plus $39/photo but includes free premium editing; Enterprise is custom-priced with service discounts — [Soona pricing](https://soona.co/pricing)
- Soona separately lists "Ghost Mannequin Styling" as a specialized add-on starting at **$129/hour** ($116/hour for Standard members, a 10% discount) — [Soona pricing](https://soona.co/pricing)
- Soona's premium photo-edit add-on costs "$9+ each" unless the shop is on the Standard membership, where edits are included free — [Soona pricing](https://soona.co/pricing)
- Pixelz's Professional plan starts at **$0.95 per image**, billed as a $95/month subscription that guarantees 200 images/day of processing capacity; its Enterprise tier is custom-priced with volume discounts and a 600+ images/day minimum — [Pixelz pricing](https://pixelz.com/pricing/)
- Pixelz's pricing page does not break out different rates for specific services (e.g., ghost-mannequin compositing vs. clipping path vs. retouching) — all per-image pricing on the page is plan-tier-based, not service-based — [Pixelz pricing](https://pixelz.com/pricing/)

### Inferences
- Soona's $39/photo base rate plus a separate, much higher hourly rate ($116–129/hr) specifically for "Ghost Mannequin Styling" implies ghost-mannequin apparel work (which requires physically stuffing/shaping garments to fake a body form, then retouching out the mannequin) is treated as a premium specialty skill distinct from ordinary flat-lay or standard on-model photography, consistent with ghost-mannequin being widely described elsewhere in the apparel-photography industry as the most labor-intensive mockup-base style — but this inference is not independently sourced beyond Soona's own pricing structure.
- Pixelz's plans are architected around per-day image throughput (200/day minimum on Professional) rather than per-shot pricing, suggesting Pixelz is positioned as a high-volume photo-editing/retouching back-end (e.g., batch clipping-path or background work) rather than a photography studio that shoots original garment photos — it is a post-production vendor, not a shoot vendor, based on the page content retrieved.

### Gaps
- No sourced data on US day-rate or per-image pricing for flat-lay or ghost-mannequin photography from a dedicated apparel/fashion photography studio beyond Soona (Squareshot's pricing page was never attempted before the search budget ran out).
- No sourced information on model release requirements for apparel photoshoots (standard release language, rights needed for a SaaS platform to reuse a model's image across thousands of different tenant-generated listings, usage-term limits a model/agency might impose) — entirely unresearched this session.
- No sourced POD-specific shot list (front/back/folded/hanging/on-model male-female-kids/lifestyle/close-up) from a studio or POD-industry source — the existing report's own shot-list table (`M1`–`M12` in `Listing images and gang sheet AI.md`) already covers this ground for InvAI's own compositing pipeline, so further duplication wasn't pursued per the instruction to avoid repeating that file, but no *external* photographer-recommended shot list was found to compare against it.
- No sourced information on how many garment colors a studio typically shoots live vs. recolors in post, or on the production techniques (even/diffuse lighting setups, "wrinkle maps," clipping paths, displacement maps) photographers use to make a photo "mockup-ready" for later Photoshop-style recoloring — unresearched this session.
- No sourced Fiverr or Upwork rate data for custom mockup-PSD creation services (the one Fiverr category-page fetch attempted returned 403) — typical turnaround and price ranges for a freelancer building a displacement-map-based mockup PSD from a client's own garment photos remain unknown.
- No data on apparel-photography agency pricing beyond Soona/Pixelz (no day-rate figures, e.g., a flat day rate for a studio + photographer + stylist booking) was retrieved.

## AI-generated blank garment photos: realism, consistency, defects, licensing, and disclosure risk

### Takeaway
Only two of the AI tools named in the brief yielded confirmed facts this session: FASHN's try-on API (which dresses a model with an existing garment photo rather than generating the garment from scratch, and explicitly licenses outputs for unrestricted commercial/e-commerce use) and Botika (an AI fashion-model generator whose own marketing claims consistency and studio quality but discloses no pricing and does not clearly state, on the page retrieved, whether it preserves or regenerates the uploaded garment's exact pixels). Nano Banana Pro, FLUX.2, GPT-image, Seedream, and Higgsfield's product/fashion features could not be researched this session (search budget exhausted; the one Higgsfield URL guessed returned 404), so there is no confirmed data this session on photoreal quality, defect patterns, or license terms for those specific models — a major gap against the brief's key question.

### Cited Findings
- FASHN's try-on API accepts a model image plus a garment reference image (which can itself be a flat-lay, ghost-mannequin, or on-model photo) and generates a composite in 10–55 seconds on its premium "Try-On Max" endpoint (5–17 seconds on the lighter v1.6 model), with Try-On Max supporting output resolution up to 4K — [FASHN API](https://fashn.ai/products/api)
- FASHN's documentation states results are "publish-ready" and emphasizes "realistic garment placement on any person" — [FASHN API](https://fashn.ai/products/api)
- FASHN pricing is credit-based with no mandatory subscription; entry-level access starts at $7.50, with volume discounts via monthly/annual commitment plans — [FASHN API](https://fashn.ai/products/api)
- FASHN's documentation explicitly states that "results generated by any FASHN API endpoint can be used for commercial purposes, including e-commerce, marketing, content creation, and digital fashion applications without additional licensing fees" — i.e., no extra commercial license is needed beyond paying for API usage — [FASHN API](https://fashn.ai/products/api)
- Botika generates "studio-quality fashion shots" by putting AI-generated fashion models (varied body types, skin tones, styles) into uploaded garments, and its product range includes on-model photography, flat-lay photos, mannequin photography, and AI fashion video — [Botika](https://botika.com/)
- Botika's marketing states "every asset is refined to match your brand's style and standards" via "fashion-trained AI" plus a retouching workflow, and cites a case study (Juan & Me) claiming production turnaround dropped from 6 weeks to 24 hours — [Botika](https://botika.com/)
- Botika's homepage does not disclose per-image or subscription pricing; it routes prospective customers to "Get Started" or "Book a Call" — [Botika](https://botika.com/)

### Inferences
- FASHN's model is architecturally a *compositing/try-on* tool, not a from-scratch garment generator: it takes an existing garment photo as an input reference and places it on a model, which — per the existing report's own analysis of try-on tools — means the print/fabric pixels come from the supplied input image rather than being hallucinated, making it suitable only for dressing *already-photographed* blank garments onto new AI models, not for generating an entirely new blank-garment photo with no starting photo at all.
- Botika's page not stating a garment-preservation mechanism (pixel-exact vs. AI-reinterpreted) is a meaningful omission for this brief's purposes: a SaaS platform relying on it to produce blank-garment mockup bases would need to directly test whether a plain gray Bella+Canvas 3001 fed into Botika comes back as that same garment or as an AI approximation of a similar garment, since the marketing copy alone doesn't resolve this.

### Gaps
- No data retrieved this session on Gemini image ("Nano Banana Pro"), FLUX.2, GPT-image, Seedream, or Higgsfield's product/fashion photo features specifically for *blank* garment generation — realism quality, defect patterns (fabric texture errors, hand artifacts, garment-shape distortion), or consistency across colors/angles for any of these models is entirely unverified this session. This is the single biggest gap against the brief and should be the first thing re-run once search/fetch access is restored.
- No confirmed license terms for GPT-image outputs were retrieved — the OpenAI docs page fetched contained only a generic pointer to "OpenAI's usage policies" with no inline text on commercial ownership, photoreal-person restrictions, or C2PA/metadata-labeling requirements.
- No information retrieved on AI-disclosure consequences specific to *base-photo* AI use (as opposed to per-design AI use, which the existing report at `/Users/bekbolsun/invai/reports/Listing images and gang sheet AI.md` already covers in detail under "Disclosure follows the base's origin" — Etsy's July 9, 2026 AI-disclosure rule, Amazon's `contains-synthetic-performer` XMP tag, and TikTok Shop's visible-AI-label rule are already documented there and were not re-researched here to avoid duplication per the task's constraint).
- No confirmed pricing for Higgsfield's product/fashion-specific features (the one URL guessed, higgsfield.ai/product-photography, returned 404); the MCP tool list shows Higgsfield has `generate_image`/product-shot presets available as a live tool in this environment, but actually invoking it was out of scope for this research task (web research, not image generation) and wasn't attempted.

## Color accuracy: brand swatches, recoloring, deltaE, and known complaints

### Takeaway
No sourced findings at all were obtained this session on official brand color swatch pages (Bella+Canvas, Comfort Colors), deltaE color-matching methodology for recoloring a single garment shot into multiple colorways, or documented complaints about wrong mockup colors — every fetch attempt in this category failed (404, empty content, or the query was never reached before the search budget ran out).

### Cited Findings
- None retrieved this session.

### Inferences
- None drawn — there is no cited material in this question to infer from.

### Gaps
- Bella+Canvas's official 3001 product page returned 404 on the guessed URL; Comfort Colors' colors page returned empty content — neither brand's official swatch/hex/Pantone reference data was retrieved.
- No data on deltaE (color-difference) methodology or thresholds used by POD platforms or mockup tools when recoloring a single photographed garment into many colorways was retrieved — this needs a fresh WebSearch pass (e.g., "deltaE garment recolor mockup accuracy", "Printify Printful wrong color complaint reviews") once the session's search budget resets.
- No documented seller/buyer complaints about mockup colors not matching delivered garment colors were retrieved (the planned query targeting Printify/Printful color complaints never executed — WebSearch was already exhausted by the time this query was attempted).
- This entire key question should be treated as fully open and re-run in a follow-up research pass; nothing here should be cited in the final report as a confirmed fact.

## What mix professional POD sellers recommend (real photos vs. mockups)

### Takeaway
No sourced findings were obtained this session on POD-seller-recommended mixes of real photography vs. generated mockups (e.g., "real photo for the hero/main image, mockups for color variants") — this question was not reached before the WebSearch budget was exhausted, and no blog/forum/YouTube URLs were guessed and fetched for it.

### Cited Findings
- None retrieved this session.

### Inferences
- The existing report at `/Users/bekbolsun/invai/reports/Listing images and gang sheet AI.md` already recommends, for InvAI's own pipeline, a "C-first, D-second" approach — real photos (option C, a house photoshoot) supplying every main/hero image, with AI-generated bases (option D) filling secondary lifestyle slots — and separately notes Amazon's standing-model requirement for apparel main images. That internal recommendation is consistent in direction with the general POD-industry pattern the brief describes wanting to confirm (real photo for hero, mockup/AI for variants), but it is InvAI's own prior analysis, not an independently sourced external POD-seller recommendation, so it should not be cited as external validation without separate sourcing.

### Gaps
- No external POD seller blog, YouTube video, or forum thread recommending a specific real-photo/mockup mix was found or fetched this session — this key question is entirely open and should be the first query run in a follow-up pass (e.g., "Printify seller forum real photo vs mockup main image", "Etsy POD seller mockup tips reddit").

## Overall research-process note for the report writer

This session's WebSearch tool hit its quota (200/200) after only 5 queries, and most follow-up WebFetch attempts at specific license/pricing URLs guessed from memory returned 403 (bot-blocked), 404 (wrong/stale path), or empty content. As a result, roughly half of the brief's key questions (licensed-mockup license terms for Envato/Creative Market/Placeit/Freepik/Etsy sellers/Pixeden/Mockup World/MockupShots; photoshoot model releases and mockup-prep technique; Fiverr/Upwork custom-PSD rates; AI model quality for Nano Banana Pro/FLUX.2/GPT-image/Seedream/Higgsfield; color-accuracy/deltaE; and the POD-seller recommended mix) have **no confirmed findings** and are flagged as Gaps rather than filled with unsourced claims from training data, per the no-fabrication instruction. The findings that *are* confirmed (Dynamic Mockups' SaaS/API pricing and white-label tier, Soona's and Pixelz's 2026 per-image/subscription pricing, Printful's Mockup Generator API existing, and FASHN's/Botika's AI try-on/model-generation capabilities and FASHN's explicit commercial-use license) are solid and dated to this session (2026-10-03) but are a partial, not comprehensive, answer to the brief. A follow-up research pass with a reset search budget is strongly recommended before this material is used to make a sourcing decision.
