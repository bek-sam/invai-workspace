# Seller mockup workflows and build-vs-buy for InvAI

**Research constraint encountered:** the session's WebSearch tool had already exhausted its
quota (shared across other agents in this workspace) before this task started — every WebSearch
call returned "budget used, 200 of 200" with zero results. All web findings below come from
direct `WebFetch` calls to specific vendor URLs (no search-engine discovery was possible), so
coverage is narrower and more vendor-self-reported than a normal pass; several planned fetches
(Gelato, Kittl, Smartmockups' own page, Dynamic Mockups' deep technical docs, Reddit/forum seller
discussions) 403'd, 404'd, or were blocked outright. This is noted per-finding below and in Gaps.

## Seller workflows: what tools top Etsy/Amazon/TikTok POD apparel sellers use, time/cost, complaints

### Takeaway
Free, vendor-locked mockup generators (Printful's, Printify's) and a cheap flat-rate stock-mockup
library (Placeit, now folded into Canva's ecosystem) cover the bulk of small-seller mockup needs
at near-zero direct cost; sellers who want their own photography or custom scenes graduate to
either a dedicated mockup-API/SaaS tool (Dynamic Mockups) or Photoshop smart-object batch actions.
No seller-survey with hard "minutes per listing" numbers was found in this pass — this is a gap,
not a confirmed zero.

### Cited Findings
- Printful's mockup generator is **completely free** for any Printful product: "No need to spend
  money on photoshoots or fancy software to get beautiful product images. All mockups for
  Printful products are totally free." Workflow is sign up, create a template, add a design, pick
  from Printful's own "lifestyle shots to clean studio backgrounds," then download — but the page
  does not state whether a seller can swap in their own custom photo background. — [Printful Mockup Generator](https://www.printful.com/mockup-generator)
- Printify's mockup generator is also free for standard templates; sellers can either upload
  their own design onto Printify's library of product photos or use an "AI mockup generator" for
  custom scenes, which is gated behind "Printify Premium" (price not stated on this page).
  Printify states unlimited, watermark-free downloads with no stated per-session cap. — [Printify Mockup Generator](https://printify.com/mockup-generator/)
- Placeit (now a Canva/Envato-family stock-asset subscription) is priced at **$7.47/month**
  (monthly) or **$8.33/month average** billed annually (listed as a "33% discount"), with a
  1-month minimum commitment once any template is downloaded. It grants access to "29,000+"
  mockup/design/logo/video assets plus "100,000+" design/music/photo assets, with commercial
  rights included. It explicitly covers apparel (t-shirts, hoodies, sweatshirts, leggings) and has
  Etsy-specific listing/banner templates. Placeit has **no stated API or bulk-generation
  feature**, and is explicitly not a fulfillment service — sellers still print elsewhere. — [Placeit Pricing](https://placeit.net/pricing)
- Dynamic Mockups' lowest paid tier is **$15/mo (billed annually, ~$19/mo if monthly)** for 3,600
  credits/year (~300/month), unlimited batch export, unlimited templates/catalogs, "clean API
  exports," and "all integrations." The free tier gives 50 one-time credits plus 3 daily
  "MockAnything AI" generations and 1 daily AI video, but **watermarks API renders**. Enterprise
  is custom-priced, starting at 5,000+ credits/month, with white-label customizer and SLA. A
  standard mockup render or API call costs 1 credit; AI "MockAnything" scenes cost 5–15 credits;
  AI mockup video costs 40–160 credits. Credit top-ups are $0.051/credit. — [Dynamic Mockups Pricing](https://dynamicmockups.com/pricing)
- Teeinblue (a Shopify/Etsy personalization-preview vendor, closer to InvAI's personalization
  flow than plain mockups) claims **20M+ personalized orders**, **$600M+ merchant revenue**
  generated through its tool, "65% of clients doubled their revenue in the first 6 months," and a
  workflow claim of "save 40 hours every week" with "10-minute product launch times" — i.e. its
  own marketing copy's substitute for an independent time-per-listing study. — [Teeinblue](https://teeinblue.com/)
- Customily (Shopify product personalizer, "#1 Product Personalizer App," "+15,000 stores," 4.9
  stars on the Shopify App Store) markets a "73% conversion rate increase" case study for live
  real-time personalization previews, and prices itself as **usage-based** ("pay for what you
  sell, and the more you sell, the less you pay per order") rather than a flat mockup-count plan —
  but its page did not disclose the actual per-order rate or tiers. — [Customily](https://www.customily.com/)

### Inferences
- The market has split into (a) free, vendor-tied mockup tools bundled into the POD fulfillment
  platforms sellers already use (Printful, Printify) for zero-incremental-cost basic mockups, and
  (b) paid, credit-metered SaaS/API tools (Dynamic Mockups) for sellers who want custom scenes,
  bulk/API automation, or white-label embedding, with cost scaling directly with render volume
  (credits). A seller doing their own Photoshop smart-object batch actions is the free/manual
  alternative implied by competitors needing to beat it on speed, but no direct seller testimony
  on PS batch-action time was retrieved this pass.
- Personalization-preview vendors (Teeinblue, Customily) are a different product category from
  static-listing mockup tools — they render *per end-customer* at checkout time, not per listing,
  which is a materially different cost/latency profile (every shopper triggers a render, not just
  every new design) and is closer to InvAI's `/photo/scene-composite` and any future "customer
  preview" feature than to batch listing-mockup generation.

### Gaps
- No survey or tutorial with concrete **minutes-per-listing** or **seller-reported dollar
  cost/month** numbers was found (WebSearch was unavailable this pass; Reddit/forum seller
  threads returned a fetch error: "Claude Code is unable to fetch from www.reddit.com"). Any
  prior researcher pass with working WebSearch should re-run queries like `"mockup" "minutes per
  listing" etsy seller` and `placeit vs dynamic mockups reddit` to close this.
- No direct seller complaints (e.g., about Placeit template staleness, Dynamic Mockups credit
  costs at scale, or Photoshop batch-action fragility) were sourced — this pass only reached
  vendor marketing pages, not independent seller commentary.
- Kittl's and Smartmockups' standalone mockup-generator pages could not be reached (Kittl's
  `/mockup-generator` URL 404'd; `smartmockups.com` redirects to `canva.com/mockups`, which itself
  403'd on fetch) — see the integration-patterns section for what this redirect implies.

## Competitor/platform features: MyDesigns, Printify/Printful/Gelato, Dynamic Mockups integrations, Customily/Teeinblue, Kittl — who lets shops bring their own photos?

### Takeaway
Among the vendors reached, **Printify is the clearest "bring your own photo" case** (users can
upload a design onto Printify's own product photography, plus a gated AI custom-scene option);
Printful's page does not confirm custom background upload; Dynamic Mockups explicitly supports
**custom Photoshop template uploads** (i.e., shops can bring their own PSD-based mockup shot into
its system) plus an embeddable "Embed Mockup Editor" for storefronts; MyDesigns focuses on
multi-channel listing/publishing automation (Etsy sync, draft publishing, title/tag generation)
with "instant mockup generation in multiple variations" but its page did not disclose whether
custom photo upload or true bulk-mockup limits exist. Gelato and Kittl could not be reached this
pass (403/404).

### Cited Findings
- **MyDesigns**: positions itself as an all-in-one "Turn Design Ideas Into Store Ready Products"
  platform. Confirmed features: "instant mockup generation" across "multiple variations" without
  manual rebuilding; direct Etsy channel sync shown with a live example of "104 products
  successfully synced to Etsy" and a "Resync Now" action; "Publish draft listings across all
  connected seller channels" with automated title/tag/SEO generation. The homepage content
  **did not state** whether sellers can upload their own custom mockup photos, nor did it give a
  bulk-mockup count limit or pricing. — [MyDesigns.io](https://mydesigns.io/)
- **Printify**: confirmed to let sellers "Upload your design" onto Printify's own product-photo
  library via its Product Creator, or use a gated AI mockup generator (Printify Premium) for
  custom scenes; unlimited, watermark-free mockup downloads with no stated per-session limit; has
  a public Printify API (link present, technical detail not reached). — [Printify Mockup Generator](https://printify.com/mockup-generator/)
- **Printful**: confirmed free mockup generator using Printful's own "lifestyle" and "studio"
  background library, with crop/adjust controls on the background image; **did not confirm**
  whether a seller can swap in a fully custom (non-Printful) photo background. No bulk-limit or
  API detail stated on this page. — [Printful Mockup Generator](https://www.printful.com/mockup-generator)
- **Dynamic Mockups**: confirmed "Custom Photoshop template uploads supported" on its pricing
  page — i.e., a shop can bring its own PSD mockup shot (its own photography, smart-objected) into
  the platform rather than being limited to Dynamic Mockups' stock template library. Separately,
  its homepage advertises an **"Embed Mockup Editor"** described as a "mockup configurator in
  your website," letting customers "upload a design and preview it on your products, on your own
  site" — stated explicitly for WordPress; Shopify and Etsy are listed among its integrations on
  the pricing page (alongside WordPress, Make, Zapier). — [Dynamic Mockups Pricing](https://dynamicmockups.com/pricing), [Dynamic Mockups homepage](https://dynamicmockups.com/)
- **Customily** (Shopify personalization/live-preview, not a static mockup tool): "real-time
  previews" during customer customization, marketed as a conversion lever ("73% conversion rate
  increase" case study cited), "+15,000 stores," usage-based pricing scaling with sales volume —
  no API/rate-limit detail disclosed on the homepage. — [Customily](https://www.customily.com/)
- **Teeinblue** (Shopify/Etsy/Boundless personalization-preview): "real-time live preview," drag-
  and-drop merchant template editor, auto-generated print files, supports simple (name/photo
  upload) and advanced (AI effects, dynamic cliparts) personalization. Platform coverage:
  Shopify (primary), Etsy ("newer integration" per the page's own framing), and Boundless
  (WooCommerce/Magento/Shopline). — [Teeinblue](https://teeinblue.com/)
- **Smartmockups**: the standalone `smartmockups.com` domain now 301-redirects to
  `canva.com/mockups` — i.e., Smartmockups' product has been absorbed into Canva's own "Mockups"
  feature rather than operating as an independent SaaS brand; the destination page itself
  returned HTTP 403 on fetch, so its current feature set/pricing could not be confirmed directly
  in this pass. — [smartmockups.com → canva.com/mockups redirect, observed via WebFetch]
- **Kittl** and **Gelato**: could not be reached (`kittl.com/mockup-generator` returned 404;
  `gelato.com/blog/mockup-generator` returned 403), so no sourced detail on either in this pass.

### Inferences
- The Smartmockups→Canva consolidation is itself a data point for the build-vs-buy question: a
  previously independent, popular mockup SaaS was acquired/absorbed into a much larger design
  platform, which is the same vendor-consolidation risk InvAI would take on by depending on any
  single external mockup API — the tool's pricing, API surface, or continued independent
  existence is not guaranteed to be stable over a multi-year horizon.
  **(Flagged as inference, not a confirmed acquisition — the redirect was observed directly, but
  no press release or Canva announcement was fetched to confirm cause; treat as circumstantial.)**
- Across every fulfillment-platform mockup tool reached (Printful, Printify), the product photo
  backing the mockup is the *platform's own stock photography*, not a photo the shop uploads —
  the "bring your own photo" capability that does exist is squarely in the dedicated mockup-SaaS
  tier (Dynamic Mockups' custom PSD upload) and in POD-adjacent personalization vendors
  (Teeinblue's photo-upload personalization), not in the free fulfillment-platform generators.

### Gaps
- Pythias and STAHLS' Fulfill Engine (named in InvAI's own `competitive-watch` skill as direct
  competitors) were not checked in this research pass at all — out of this task's assigned scope
  but a notable blind spot if a later pass wants mockup-specific competitive detail on them.
  ShopVida and "other" named vendors in the task were likewise not reached.
  **These are explicit gaps: no sourced finding exists for Pythias, STAHLS' Fulfill Engine,
  ShopVida, Kittl, or Gelato's mockup features in this note.**
- Could not confirm Dynamic Mockups' Canva-app integration (the task asked specifically about a
  Canva app) — only Shopify, Etsy, WordPress, Make, and Zapier were confirmed from the pricing
  page; a dedicated Canva app may or may not exist.
- MyDesigns pricing and bulk-mockup limits were not disclosed on the page reached; a pricing-page
  fetch was not attempted in this pass (homepage only).

## Integration patterns: embedding a third-party mockup API, and pitfalls

### Takeaway
Dynamic Mockups' own documented pattern is pay-per-render API calls (1 credit per image, ~1
second per render, "100 mockups in 100 seconds" for bulk) plus an embeddable iframe-style
"Embed Mockup Editor" for storefront-level customization — the two integration shapes InvAI would
most plausibly adopt if it bought rather than built. Concrete technical detail on caching,
webhooks, and rate limits was not available in the public docs page reached in this pass; this is
a real gap, not a "no limits exist" finding.

### Cited Findings
- Dynamic Mockups' Mockup Generator API "accepts template IDs and design files, returning
  generated images in approximately one second," with client libraries for JavaScript, Python,
  Laravel, and Rails; free tier includes "50 free credits to start, 1 credit per image"; bulk
  generation is cited at "100 mockups in 100 seconds." — [Dynamic Mockups homepage](https://dynamicmockups.com/)
- The same vendor separately sells an "Embed Mockup Editor" ("mockup configurator in your
  website") explicitly for WordPress ("customers upload a design and preview it on your products,
  on your own site") as a distinct product from the plain render API — i.e., two integration
  patterns exist side by side: (1) server-to-server API calls per render for a shop's own backend
  to drive, and (2) an embeddable front-end widget/iframe a shop installs directly for end-
  customer-facing personalization. — [Dynamic Mockups homepage](https://dynamicmockups.com/)
- Pricing-tier gating is itself a pitfall pattern: the **free tier watermarks API renders**, so any
  production integration must be on a paid plan before API output is usable for real listings —
  a business building on this API cannot develop/demo against production-quality output for free.
  — [Dynamic Mockups Pricing](https://dynamicmockups.com/pricing)
- Credit-based billing (1 credit = 1 standard render, 5–15 credits for AI scene generation, $0.051
  per top-up credit) means **cost scales linearly with the number of renders**, which for a
  multi-tenant platform like InvAI reselling mockups to many shops means the API's own per-image
  cost must be priced into InvAI's credit system (as InvAI already does for its own
  `PHOTO_TEMPLATE_CREDITS`/`PHOTO_SCENE_CREDITS` internal pricing per `invai-docs/decisions/0023-listing-photos-pipeline.md`
  — a decision also noted in the companion code-inventory note at
  `research_notes/Listing images and gang sheet AI/invai_image_pipeline_inventory.md`). — [Dynamic Mockups Pricing](https://dynamicmockups.com/pricing); cross-reference to InvAI's own ADR 0023.

### Inferences
- The watermark-on-free-tier and per-credit billing pattern means any "buy" option for InvAI would
  (a) require a paid contract before any customer-visible output is possible, and (b) pass variable,
  volume-linked costs straight through — at the "100 designs × 5 colors × 12 images/month" scale
  given in the task (6,000 images/month), a Dynamic-Mockups-style API at roughly 1 credit/render
  and ~$0.051/credit-equivalent-topup would cost on the rough order of **$300+/month in render
  credits alone at list top-up rates**, before any InvAI markup — though the Pro plan's bundled
  ~300 credits/month would not cover this volume and would require either Enterprise pricing
  (custom, unlisted) or heavy top-up purchases; this is an estimate from the one pricing page
  reached, not a quote, and should be treated as directional only.
- No outage/SLA/rate-limit numbers were published on the public pages reached, which is itself a
  pitfall signal: a platform depending on this API for a golden-path feature (e.g., attaching
  approved photos to a live listing draft) would need its own retry/backoff and a cached-last-good
  fallback, because the vendor's own public materials give no committed uptime or throughput
  number to design against.

### Gaps
- Could not reach `docs.dynamicmockups.com`'s deeper Render API reference (only the quickstart
  page loaded, which explicitly lacked caching, webhook, rate-limit, and outage-handling detail) —
  a follow-up fetch of the specific "Render API" sub-page is needed for real engineering numbers.
- No independent (non-vendor) account of an outage, rate-limit throttling incident, or vendor
  lock-in complaint for any mockup API was found in this pass (forum access was blocked and
  WebSearch was unavailable) — this is an open gap, not a "no incidents occurred" finding.
- Webhook-based async render patterns (vs. synchronous 1-second API calls) were not confirmed
  either way for Dynamic Mockups or any other vendor in this pass.

## Build-vs-buy for InvAI, grounded in the existing imaging code

### Takeaway
InvAI's `invai-imaging` already has a full, working compositing pipeline — fold displacement from
a height map, multiply/screen garment shading, print-area placement, and (for AI scenes) image
registration plus two drift/design-lock checks — but every garment "base" today is **100% code-
drawn vector art**, never a real photograph. Accepting a shop's own real photo as a mockup base
would require building several net-new capabilities invai-imaging does not have (mask/print-area
extraction from an arbitrary photo, displacement-map derivation from photo geometry, occlusion
handling for things like a model's arm or hood string crossing the print area) rather than
extending existing code paths — this is a real, non-trivial build, not a config change, and is the
central build-vs-buy fact this note can confirm directly from the code.

### Cited Findings
- The garment template library (`invai-imaging/app/garments.py`) draws every garment piece from
  Bezier paths "in inches on an adult-L garment," entirely by code — comment: "Pillow layers in
  garment inches... garment's colors sit under its 2x mask" (`garments.py:100-102`). Each
  template's shading comes from three painted raster maps: `shadow` (multiply), `highlight`
  (screen), and `height` ("height's gradient displaces the print, so folds bend it,"
  `garments.py:14-15`) — all hand-authored, not derived from any photographed garment.
- The fold-displacement math that bends a printed design around garment folds reads the `height`
  map and computes a per-pixel shift: `_shift(height, ppi)` — "Per-pixel print displacement (px)
  from the fold height map's gradient" (`invai-imaging/app/photos.py:141-147`). This machinery
  already exists and is reused by the AI-scene pipeline (`scenes.py`) — so the *math* for
  displacing a design around a surface already exists in the codebase.
- Garment shading/tinting is `_garment_rgb(maps, rgb)` (`photos.py:102-109`), which tints a blank
  garment color via the shadow/highlight maps — again, driven by hand-painted maps, not anything
  derived from a photo's actual lighting.
- Print-area placement and sizing is `_place(maps, w_in, h_in)` (`photos.py:112-121`), which reads
  a fixed `Template.print_area` box defined per garment/view in code
  (`garments.py:317` `print_area: Box` field on the `Template` dataclass) — i.e., print-area
  calibration today is a constant authored once per template, not something computed from an
  input image.
- The only path that ever touches a non-code-drawn image is the AI-scene pipeline
  (`invai-imaging/app/scenes.py`), which registers an **AI-generated** scene back to its own
  blank-template base via "normalized cross-correlation of edge maps (coarse-to-fine scale +
  translation search)" (`scenes.py:375-433`), then runs `outline_check` (garment-outline alignment
  ring around the print box) and `design_lock_score` (SSIM-based print-area drift check)
  (`scenes.py:445-504,551-583`). This registration/drift-check machinery is the closest existing
  analog to "accept an external image and align a print area onto it" — but it is built
  specifically against the *provider's own return of the same blank template it was given*, not
  against an arbitrary shop-submitted photo of a real garment with unknown geometry, lighting, or
  occlusion.
- The contract layer confirms there is no "real photograph" input today: `PhotoImageSource` is
  typed as only `"template"` or `"ai_scene"` (`invai-contracts/src/schemas/photos.ts:58-60` per the
  companion inventory note) — nothing in the schema currently models a shop-uploaded photo as a
  mockup base at all.
- (All of the above cross-checked directly via `grep -n` against `invai-imaging/app/garments.py`
  and `invai-imaging/app/photos.py` in this session, matching the companion inventory note at
  `research_notes/Listing images and gang sheet AI/invai_image_pipeline_inventory.md`, which
  documents the same two pipelines in more detail including decision 0022/ADR 0023 and the
  B-272…B-291 backlog trail of realism defects — notably **B-287** (scene lighting tints a white
  blank beige; hoodie drawstrings show through the print) and **B-289** (no true flat-lay base,
  reuses the on-figure base) as concrete evidence the current vector-template approach already
  has visible realism gaps even before adding real-photo support.)

### Inferences — what "accept a real photo base" would require to build, vs. buying
- **Mask/print-area extraction from an arbitrary photo**: today `print_area` is a hand-set
  constant per template (`garments.py:317`); a real photo of a shop's own garment-on-model or
  flat-lay shot would need either (a) a manual calibration UI where a human drags a quad/box onto
  the photo once per photo (cheapest to build, matches what a designer would do in Photoshop
  anyway), or (b) an automatic garment-segmentation model to find the printable region — the
  codebase has no segmentation/ML-vision dependency today (it's Pillow + pyvips, deterministic
  geometry only), so (b) is a new ML capability, not an extension.
- **Displacement-map extraction from a photo**: the existing `height` map is hand-painted per
  template; deriving an equivalent fold/wrinkle map from a real photo's actual fabric folds would
  need either normal-map estimation from shading (a nontrivial photometric-stereo-style problem)
  or accepting a flatter, lower-realism result (skip displacement for real-photo bases, print
  "flat" onto the photo) — the latter is a much smaller build than matching current on-model
  realism, but then real-photo mockups could look *less* convincing than today's drawn-and-shaded
  templates on folds, which would be a regression on the exact axis (realism) the task is probing.
- **Occlusion** (a sleeve, drawstring, hand, or hair crossing the print area) has **zero existing
  handling** — the current pipeline composites directly into a rectangular print-area box with no
  concept of "something in front of the print." B-287 already shows this gap even in the fully
  synthetic AI-scene path (hoodie drawstrings show through the print at half strength) — i.e., the
  team's own backlog already flags that *even the controlled, code-drawn case* doesn't handle
  occlusion correctly today, which strongly implies arbitrary real-photo occlusion is materially
  harder and currently unbuilt.
- **External-API ("buy") option**: Dynamic Mockups' custom-PSD-upload feature (confirmed above)
  is the direct buy-side equivalent of what "accept a real photo base" would need to build —
  vendors already solved generic smart-object-style photo mockups by having the *shop or a
  designer* pre-author a PSD with smart-object placement once per photo (not deriving placement
  from pixels automatically), which is the same "cheap, manual calibration" path (a) above, just
  done in Photoshop/PSD format inside a third-party tool rather than inside invai-imaging. This
  suggests the lowest-risk version of "build" (manual print-area calibration per uploaded photo,
  no automatic segmentation, no displacement derivation, flat print onto the photo) is roughly
  comparable in user effort to what sellers already do with Photoshop smart objects or a vendor's
  template-upload flow — the hard, expensive-to-build parts (auto-segmentation, photometric
  displacement, occlusion) are exactly the parts no reached competitor appears to expose as
  "automatic" either (none of Printful, Printify, Dynamic Mockups, MyDesigns confirmed automatic
  photo-geometry extraction in this pass; Dynamic Mockups' "custom template" is PSD-authored, not
  auto-derived).
- **Cost/control/IP tradeoff**: buying means every shop design is sent to a third-party API as
  part of each render — a real data-exposure change from InvAI's current architecture, where per
  decision 0022/ADR 0023 "the design's pixels are only ever composited by invai-imaging,
  deterministically, never drawn or altered by any image model" (even the *AI-scene* path keeps
  the design out of the external provider's hands, sending it only a blank masked base). Routing
  real-photo mockup compositing through an external mockup API would be a **new category of
  third-party data exposure** that cuts against InvAI's own existing design-lock principle, unless
  InvAI only sent the *photo* (not the design) externally and still composited the design locally
  — which is architecturally possible (use a bought tool only for photo calibration/background
  prep, keep InvAI's own compositor for the final design placement) and is the most consistent
  **hybrid** option with InvAI's existing stance: buy/borrow a tool for one-time template
  *creation* (calibrating print-area + optional flat displacement from a shop's photo, done once
  per photo, possibly even using a competitor's PSD workflow manually), then run InvAI's own
  `compose()`/`_shift()`/`_garment_rgb()` pipeline at scale for every actual render — reusing
  already-built, already-tested code instead of paying a per-render credit fee at the "100 × 5 ×
  12 = 6,000 images/month" volume named in the task.
- At that stated volume (100 designs × 5 colors × 12 images/month = 6,000 renders/month), the
  external buy option's own public pricing (Dynamic Mockups Pro ≈ 300 credits/month bundled,
  $0.051/credit beyond that) implies roughly **(6,000 − 300) × $0.051 ≈ $291/month** in marginal
  top-up cost alone on top of the $19/month Pro subscription for *one shop* at that volume — before
  any InvAI markup, multiplied by every shop on the platform if InvAI resold per-shop volume
  through the same vendor account, which scales linearly and could become the platform's largest
  single vendor line item at "mid/large shop" scale; whereas InvAI's own `compose()` path has
  compute cost only (no per-image vendor fee), at the already-identified cost of peak RSS 570–
  700MB per 16-template set flagged as an open item (B-278, `backlog.md:333`) — i.e., building
  scales on infra/ops cost (already a known, tracked problem) while buying scales on direct
  per-render vendor spend that compounds across tenants.

### Gaps
- No direct cost quote for "accept a real photo + composite a design onto it" exists from any
  vendor reached in this pass — the $291/month estimate above is derived arithmetic from one
  public pricing page, not a vendor-confirmed figure for this exact use case, and should be
  labeled an estimate in any downstream report.
- No existing automatic garment-segmentation or photometric-displacement library was evaluated for
  feasibility/cost in this pass (e.g., a pretrained cloth-segmentation model) — if InvAI does want
  the automatic (non-manual-calibration) version of real-photo support, a follow-up technical
  spike against a specific model/library is needed; this note only establishes that no such
  capability exists in the repo today.
- invai-web's listing-photo UI (where a shop would upload such a photo, per the companion
  inventory note's own gap) was not reached in this pass either — out of this task's scope
  (imaging-side only) but relevant to any follow-on spec.
