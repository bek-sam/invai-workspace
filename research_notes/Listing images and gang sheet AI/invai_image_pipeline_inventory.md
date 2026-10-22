# InvAI listing-image / mockup / draft pipeline inventory (internal code research)

Note on sourcing: this is an internal, read-only codebase inventory (no web sources exist for
this topic). Citations are `path:line` into the InvAI repos at `/Users/bekbolsun/invai`, in place
of URLs. All claims below were read directly from the cited file/line; nothing is inferred
without being labeled "Inference".

## How are mockups and listing photos made today (imaging/backend/contracts/web)?

### Takeaway
There are **two separate, unrelated pipelines**. (1) `/mockup` in invai-imaging is an old,
simple, single-view "flat tee" mockup (vector-drawn, tinted, one design on the chest) used
elsewhere in the product (catalog/design previews). (2) `/photo/*` in invai-imaging is the much
larger, dedicated **listing-photos pipeline** (ADR 0023, decision 0022, wave 26/27) that produces
marketplace-ready photo sets: phase A composites the shop's real design onto code-drawn garment
templates (no stock art, no AI); phase B asks an image-generation provider (mock by default, or
OpenAI GPT Image when explicitly enabled) for a *blank* lifestyle scene and then composites the
design onto it afterward with two drift checks. Nothing in either pipeline uses photographic
garment assets, 3D rendering, or real fabric texture — garments are 100% vector/bezier line art
with painted shadow/highlight/height maps.

### Cited Findings
- `/mockup` endpoint: single flat-tee silhouette, vector bezier outline on a 1000-unit grid,
  tinted by blank color via multiply (shadow) + screen (highlight), design pasted into a fixed
  "chest box" (30%w x 40%h of frame) — `invai-imaging/app/mockups.py:1-165`; registered at
  `invai-imaging/app/main.py:475-483` (`POST /mockup`), called from backend at
  `src/integrations/imaging/client.ts:438-444` (method `mockup`).
- `/photo/*` listing-photos pipeline: garment template library — 4 garments (tee, hoodie,
  crewneck, tank) x 4 views (front_flat, folded, back, on_model_white) + 2 scene-base views
  (on_model_white, lifestyle_base) — `invai-imaging/app/garments.py:1-35,30-37`. Everything
  "drawn by code from bezier paths, in inches on an adult-L garment" — `garments.py:4-7`.
  Templates carry coverage masks (`front`/`back`), a neutral grey mannequin (`figure`,
  `figure_rgb`), and shading maps (`shadow` multiply, `highlight` screen, `height` displacement
  for folds) — `garments.py:9-17`.
- Compositing (phase A): `invai-imaging/app/photos.py:150-191` (`compose()`) places the design at
  its real physical size inside the template's `print_area`, applies per-pixel fold displacement
  from the height map (`_shift`, `photos.py:141-147`), shades the garment via
  multiply(shadow)/screen(highlight) (`_garment_rgb`, `photos.py:102-109`), and (optionally)
  renders a white DTF "underbase" preview under semi-transparent ink on dark blanks
  (`UNDERBASE_LUMA`/`UNDERBASE_GAIN`, `photos.py:33-36,180-189`). Output is JPEG (Q92, 4:4:4,
  sRGB profile) or PNG with optional XMP `dc:subject` keywords — `photos.py:39-41,249-261`.
  Per-channel marketplace presets (pixel size, white-background requirement, min fill ratio,
  "photo_required") are a fixed table: `amazon_main`, `amazon_alt`, `etsy`, `shopify`, `tiktok`,
  `walmart` — `photos.py:54-63`. Automated checks run on the encoded bytes: background white,
  fill ratio, longest side, "illustration_not_photo" (drawn templates fail Amazon's main-image
  photo requirement) — `photos.py:286-302`.
- Compositing (phase B, AI scenes): `invai-imaging/app/scenes.py` — `/photo/scene-base` draws a
  blank garment + OpenAI-style edit mask (alpha: transparent = provider may draw, opaque = keep)
  with only the print area + 0.5in margin protected (`scenes.py:1-6,43-45,291-316`).
  `/photo/scene-composite` takes the provider's returned scene, registers it to the base by
  normalized cross-correlation of edge maps (coarse-to-fine scale+translation search,
  `scenes.py:375-433`), runs two checks — `region_changed` (garment outline alignment, ring
  around the print box, `outline_check`, `scenes.py:445-504`) and a sub-check `print_box_foreign`
  (nothing drawn inside the protected box, `scenes.py:507-535`) — then restores the exact blank
  color in the print-area band, relights it from the scene's luminance (bounded gain/shade,
  `scenes.py:629-636,750-828`), composites the real design with fold displacement, and runs
  `design_drift` (SSIM of the printed region vs. source design, `design_lock_score`,
  `scenes.py:551-583`). A first failure of either check regenerates once; a second failure marks
  the image non-approvable (ADR 0023 §2, `invai-docs/decisions/0023-listing-photos-pipeline.md:13`).
- Backend `photos` module: `invai-backend/src/modules/photos/{service.ts,scenes.ts,router.ts,
  jobs.ts,push.ts,purge.ts,zip-readme.ts,contrast.ts}`; DB schema at
  `invai-backend/src/db/schema/photos.ts`. `service.ts` owns credit charging, set/image lifecycle,
  attach-to-draft, export; `scenes.ts` owns the phase-B job (scene-base -> provider ->
  scene-composite -> charge) per `invai-backend/src/modules/photos/scenes.ts:16,49,99`.
- Contract: `invai-contracts/src/contract/photos.ts` (procedures) and
  `invai-contracts/src/schemas/photos.ts` (shapes). Garments: `GARMENT_TYPES = ["tee","hoodie",
  "crewneck","tank"]` (`schemas/photos.ts:16`). Views: `TEMPLATE_VIEWS = ["front_flat","folded",
  "back","on_model_white"]`, plus `"lifestyle"` for phase B (`schemas/photos.ts:21-23`). Channels
  with a photo preset: amazon, etsy, shopify, tiktok, walmart (`schemas/photos.ts:29-36`). Scene
  kinds the provider may draw: studio, home, outdoor, street, cafe, workplace, flat_lay
  (`schemas/photos.ts:65-73`). `PhotoImageSource` is only `"template"` or `"ai_scene"`
  (`schemas/photos.ts:58-60`) — there is no "real photograph" source; nothing in the system ever
  ingests an actual camera photo of a garment.
- AI listing drafts: `invai-backend/src/modules/ai/service.ts` attaches approved photo storage
  keys to a draft (`attachToDraft`, `service.ts:648-709`), sets `imageDisclosures.aiGenerated`/
  `syntheticPerformer` which the Etsy/Amazon export reads (`service.ts:686-709,861-873,1049`).
  Draft generation itself (title/description/tags) is a separate AI-text route in
  `invai-backend/src/modules/ai/*`; no image model ever runs inside listing-draft text
  generation — drafts only reference photo S3 keys produced by the photos module.
- invai-web: draft detail screen fetches signed URLs per mockup key, "up to 20 with attached
  photos" per backlog note (`invai-docs/waves/backlog.md:331`, B-276); exact web file not read in
  this pass beyond backlog citation (the backlog item names
  `invai-web/.../drafts.$draftId.tsx` around line 520).

### Inferences
- The "unrealistic" look is a direct, structural consequence of decision 0022: the platform
  *deliberately* never lets an image model touch design pixels, and (until OI-25 is answered)
  defaults to a free deterministic mock scene generator instead of a real photographic scene
  model. The garment itself is also never a photograph — it is parametric vector art with painted
  shading, not a 3D-rendered or photographed object, so fabric drape, true folds, and ambient
  occlusion are approximated by hand-tuned 2D gradients rather than physically simulated.

### Gaps
- Did not read invai-web's listing-photos screens/components directly (only backlog citations);
  a UI-side researcher may want `invai-web` grep for `photos.` client calls and the review note
  at `invai-docs/waves/26/reviews/plan-architect-r1.md`.

## What do decisions 0022/0023 and 0006 say, and what other decisions/backlog items cover photos/mockups/image-gen/video?

### Takeaway
Decision 0006 cut "AI design generation" (an image model inventing new artwork) from v1 for IP/
Etsy Creativity Standards reasons. Decision 0022 (owner, 2026-10-02) explicitly carves out
"AI listing photos" as a *different* feature: an image model may draw scenes/garments/people
*around* an already-uploaded design, but the design's pixels are only ever composited by
invai-imaging, never generated or altered by a model. Decision/ADR 0023 is the full technical
spec for the `photos` contract (design lock, two-check drift rule, disclosure rules, credits,
job/queue pattern, retention). A large, specific backlog trail (B-272 through B-291) documents
exactly where today's output still looks fake or is otherwise rough, including two items the user
should know about directly: **B-287** (lifestyle scene lighting tints a white tee beige; hoodie
drawstrings show through the print at half strength) and **B-289** (flat-lay scenes reuse the
on-figure base, so a "flat lay" request still shows a human figure).

### Cited Findings
- Decision 0006 "v1 cuts and deferrals": "AI design generation: cut, because of IP risk and Etsy
  Creativity Standards." — `invai-docs/decisions/0006-v1-cuts.md:8`. Reopening requires a
  `scope-change-request` approved by PM/owner — `0006-v1-cuts.md:19`.
- Decision 0022 "AI listing photos — the design's pixels are never generated or edited by a
  model" (accepted 2026-10-02, owner type): SCR-008 is a *different* feature from SCR-007
  ("original AI designs from a niche brief", still open/undecided under owner-inbox OI-17,
  which would reopen 0006) — `invai-docs/decisions/0022-listing-photos-design-lock.md:8`.
  Decision text: "AI-generated scenes, garments and people for listing photos are in scope" (an
  image-gen provider, deterministic mock by default, OpenAI GPT Image only when
  `IMAGE_GEN_PROVIDER=openai`) — `0022-...md:13`. "AI generation of design artwork itself stays
  cut" — `0022-...md:14`. "The design's pixels are only ever composited by invai-imaging,
  deterministically, never drawn or altered by any image model" — `0022-...md:15-17` (phase A:
  real design on a drawn template, real blank hex, no AI call touches the design; phase B: the
  provider gets only a blank masked base, imaging composites the design onto the returned scene,
  with two design-lock checks that reject a failed composite before the shop ever sees it).
  Disclosure follows the source, not the design: a drawn template carries no AI disclosure; an
  AI-generated scene gets Etsy's AI-use disclosure; any photoreal AI person gets XMP
  `contains-synthetic-performer` (Amazon rule) — `0022-...md:18`. Approval gate: no image leaves
  InvAI (zip, draft attach, or Shopify push) before a person with `photos.manage` approves it —
  `0022-...md:19`.
- ADR 0023 "Listing photos pipeline" (accepted 2026-10-02, architecture type), the technical
  reference named by 0022: design lock (design pixels enter one process only, `/photo/render`,
  `/photo/scene-composite`; phase B sends only a blank masked base; the analysis/vision route gets
  only the design's small preview, "never to generate from it") —
  `invai-docs/decisions/0023-listing-photos-pipeline.md:12`. Two-check drift rule detail incl.
  one regenerate-then-fail path — `0023-...md:13`. Disclosure columns/flags —
  `0023-...md:14`. Approval gate and export paths (`exportZip`, `pushToShopify`; bulk CSVs carry
  no image URLs) — `0023-...md:15`. Credits: `PHOTO_TEMPLATE_CREDITS = 1`,
  `PHOTO_SCENE_CREDITS = 10` (owner may change), charge guard via `SELECT ... FOR UPDATE`,
  `createSet` refuses `CREDITS_EXHAUSTED` up front, phase B also checks
  `IMAGE_DAILY_CAP_REACHED` and `AI_SPEND_CAP_REACHED` — `0023-...md:16`. Everything heavy runs
  on the job queue (`analyzeDesign` enqueues on the `ai` queue; `createSet` enqueues one
  render-queue job per composition at lower priority than gang-sheet compose) —
  `0023-...md:17`. `pushToShopify` is the only channel with an API push; everything else is
  zip-only until adapter/marketplace approval exists — `0023-...md:18`. Retention: raw provider
  scenes kept 7 days for drift review then purged; zips 30 days, rebuilt on demand —
  `0023-...md:20`.
- Backlog trail (file `invai-docs/waves/backlog.md`), all under the "AI listing photos" feature:
  - B-272 "AI listing photos, phase A" — done, wave 26 — `backlog.md:327`.
  - B-273 "AI listing photos, phase B" — done wave 27, "on mocks; real image generation waits on
    OI-25" — `backlog.md:328`.
  - B-275 `files.canReadKind` lets any member (presser included) read photo-kind keys; should map
    to `photos.read` — open P3 — `backlog.md:330`.
  - B-276 draft detail fetches one signed URL per mockup key, up to 20, unbatched — open P3 —
    `backlog.md:331`.
  - B-277 folded view's fold sits ~16.6in below the shoulder, partly hiding a max-size front print
    (decide if fold should sit below the print area ~23in) — open P3 — `backlog.md:332`.
  - B-278 imaging photo renders: peak RSS 570-700MB across a 16-template set (Pillow drawing 2x);
    suggests pyvips or pre-rendered masters — open P3 — `backlog.md:333`.
  - B-279 control characters in an XMP subject could break the XMP packet; `/photo/palette` not
    in HEAVY_PATHS — open Low — `backlog.md:334`.
  - B-280 per-channel photo maxima are 20 for every channel, but Amazon allows 9 and TikTok is
    stricter; `ratelimit.test.ts` flaky under full-suite load — open P3 — `backlog.md:335`.
    (Confirmed in code: `MAX_PHOTO_IMAGES_PER_LISTING = 20` is a single flat constant —
    `invai-contracts/src/schemas/photos.ts:224`, used at both attach and push,
    `schemas/photos.ts:465,498` — with no per-channel override.)
  - B-281 `attachToDraft` accepts a draft of another design (needs a contract reason code);
    render charges can overdraw by at most one set when credits drop between create and render;
    analysis charged under `photo_image` kind, should be `photo_analysis` — open P3 —
    `backlog.md:336`.
  - B-282 compliance follow-ups: an apparel on-model check for `amazon_main` once real
    (non-illustration) photos exist; re-verify Amazon's synthetic-performer keyword wording; TikTok
    cover white-bg / Walmart `min_fill` rules; voided render files remain in storage — open P3 —
    `backlog.md:337`.
  - B-284 `--color-warning` text contrast ~2.26:1; listing-photos attach dialog listbox has no
    arrow-key nav — open P3/a11y — `backlog.md:339`.
  - B-285 contracts README missing `photos` namespace docs; stale set-id error still shows Retry
    on access-denied; Spanish analysis error cut off at 390px — open P3 — `backlog.md:340`.
  - B-286 Shopify photo push adds a `[img <8 hex>]` alt-text tag (needed to match media still
    processing) that screen readers read aloud — open P3/a11y — `backlog.md:341`.
  - **B-287 "Lifestyle scenes: scene lighting tints the blank (a white tee looks beige in the mock
    warm scene), so the photo may misstate the blank color; and hoodie drawstrings show through
    the print at half strength. Add a blank-color fidelity check (deltaE on the garment outside
    the print box) and draw drawstrings under the print"** — open P2, source
    `invai-docs/waves/27/wave.md` ("tech lead look at /tmp/t272/out/contact.jpg") —
    `backlog.md:342`. This is a directly cited realism defect.
  - B-288 a retried-then-successful 5xx from the image provider can under-count spend up to 2x —
    open P3 — `backlog.md:343`.
  - **B-289 "Lifestyle `flat_lay` scenes reuse the on-figure base, so a flat-lay request still
    shows a figure; add a flat-lay scene base in imaging"** — open P3 — `backlog.md:344`. Confirms
    there is no true flat-lay (garment-only, no mannequin) scene base today.
  - B-290 photo zip README is channel-generic (Etsy disclosure line leaks into Amazon/TikTok/
    Walmart READMEs) — open P3 — `backlog.md:345`.
  - B-291 Shopify push idempotency key not renewed after a failed push; "sample scenes" UI note
    keys off analysis source not image provider; roles without `channels.read` never see Push —
    open P3 — `backlog.md:346`.
- SCR-007 ("original AI designs from a niche brief", B-159) is a *separate, still-open, not-yet-
  approved* idea that would reopen decision 0006: "Original AI designs from a niche brief:
  image-gen adapter with mock, generation jobs, upscale and background removal, hoodie mockup,
  Ideas screen, batch approval, credits, evals; publish Shopify first" —
  `invai-docs/waves/backlog.md:204` — gated on "needs SCR, spend" and owner-inbox OI-17.
- B-148 "Agent-ready listings: required structured attributes per channel... validator
  completeness score, export" — proposed, not yet built — `invai-docs/waves/backlog.md:193`.
- B-151 "Design risk gate: OCR + trademark + USPTO TSDR + web image similarity... + pHash vs own
  catalog" — proposed, needs SCR/spend — `invai-docs/waves/backlog.md:196`. (Trademark-risk
  checking, not image generation per se, but part of the same "AI listing" surface.)
- B-158 "Pack photo proof: one photo per order at pack, no label or PII in frame, 90-day
  retention" — proposed, needs SCR — `invai-docs/waves/backlog.md:203`. This is a production-
  floor pack-verification photo, unrelated to listing imagery.
- No backlog or decision hits for "try-on" or "video" were found by grep across
  `invai-docs` for those exact terms in this pass beyond the items above — i.e., there is
  currently no try-on feature and no video/motion feature anywhere in decisions or backlog.

### Inferences
- The owner has already been offered the "turn on real photo generation" lever (OI-25) and has
  not yet answered it; the system is running on the mock image provider by default today, which
  is the most proximate reason lifestyle-scene output looks synthetic/generic (flat gradient +
  primitive shapes, see next section). Template (phase A) photos are not gated by OI-25 at all —
  their "unrealistic" look comes from the vector-drawn garment itself, not from a disabled AI
  provider.

### Gaps
- Did not find any decision or backlog item specifically about "try-on" or photorealistic video;
  confirmed these are simply absent from scope, not merely deferred under a named decision.

## What blank garment assets exist, and why does output look fake?

### Takeaway
There are **no raster/photographic blank-garment assets at all** (no PNG/JPG shirt photos, no
3D renders) anywhere in `invai-imaging`. Every garment, view, and even the "lifestyle" scene base
is generated at request time from hand-authored bezier-curve geometry plus 2D painted
shadow/highlight/height maps. This is a deliberate, documented design choice (see decision 0022,
"never downloaded stock art"), not a missing-asset bug — but it is also the direct cause of the
"flat paste, synthetic shirt drawing" look, because there is no real fabric weave, no physically
based lighting, and no camera optics (depth of field, sensor noise, lens falloff) anywhere in the
render.

### Cited Findings
- Asset search across `invai-imaging` for `.png`/`.jpg`/`.svg` outside caches/venvs found only
  test-fixture/demo artifacts (a stored sample scene-logo PNG and a handful of seeded raw "scene"
  JPGs under `.storage/<company>/photos/scenes/raw/...`, which are *outputs* of past runs /
  fixtures, not source blank-garment assets) — confirmed via filesystem listing; no shirt/garment
  template images exist on disk.
  - `invai-imaging/.storage/11111111-2222-4333-8444-555555555555/photos/scenes/raw/rv-perturbed-tee-1B3A6B.jpg` etc. are seeded test scenes, not design-time blank assets.
- Garment geometry is defined purely as inch-coordinate bezier control points per garment
  (`tee_half`, `long_half` for hoodie/crewneck, `tank_half`) with per-garment `GarmentSpec`
  boxes for front/back print area, fold width, arm segments — `invai-imaging/app/garments.py:
  196-309`.
  Explicit adult-L print-area sizes are hard-coded, e.g. tee front max 12x16in, hoodie front
  print above the kangaroo pocket at 15.5in — `garments.py:262-296` (comments at `garments.py:
  262,274`).
  "Everything is drawn by code from bezier paths, in inches... so the template's physical scale
  is exact" — `garments.py:4-7`.
- Shading model is hand-tuned 2D maps, not simulated lighting or fabric texture: `shadow`
  (multiply layer, 255 = none), `highlight` (screen layer, 0 = none), `height` (128 = flat,
  gradient displaces the print so folds "bend" it) — `garments.py:13-15`. Folds/seams are drawn as
  individual stroked bezier curves with fixed darkness/blur amounts (`fold()`, `seam()`,
  `garments.py:156-163`), e.g. `c.fold(..., 0.9)` / `0.6` depth constants scattered through
  `_draw_body` (`garments.py:379-438`) — i.e., every wrinkle is a manually placed brushstroke, not
  a physically based drape simulation.
  A single soft radial `highlight` ellipse stands in for ambient/overhead studio lighting on every
  garment (`c.ellipse("highlight", 0, 12.5, 6.5, 7.5, 22)` for the tee, similar for hoodie/
  crewneck/tank) — `garments.py:383,425,438`.
  The on-model "figure" is a flat-grey mannequin silhouette (neutral RGB `(206,205,203)`, edge
  `(168,166,163)`) built from simple polygons/ellipses for torso, legs, arms, head — no face, no
  skin tone options, no photographic human — `garments.py:40-42,562-601`.
- No real fabric texture or weave is rendered anywhere: the "blank" is a flat RGB color
  (`parse_hex(blank_hex)`) multiplied by the shadow map and screened by the highlight map
  (`_garment_rgb`, `invai-imaging/app/photos.py:102-109`) — i.e., color + two greyscale paint
  layers, not a material/texture model.
- The design itself is pasted with real-world fold displacement (`_shift`, `photos.py:141-147`)
  and a flat shading multiplier tied to the same `shadow` map (`ink = art_rgb * (1 - (1-shade)*0.5)`,
  `photos.py:186`) — this is the most "real" part of the render (the print follows the garment's
  folds), but it still rides on top of an inherently flat, hand-drawn garment.
- Lifestyle scene bases (`lifestyle_base` view) are the same vector on-model figure drawn smaller
  (`LIFESTYLE_FILL = 0.62`) against a flat neutral grey-beige backdrop color
  (`LIFESTYLE_BG = (228, 226, 222)`), intended only as a masked "placeholder" for an image model
  to redraw the background — `garments.py:36`; `scenes.py:46-47,299-316`. B-289 confirms
  "flat_lay" currently reuses this same on-figure base instead of a true flat-lay (garment alone,
  no figure) base — `invai-docs/waves/backlog.md:344`.
- The deterministic **mock** image provider (used whenever `IMAGE_GEN_PROVIDER` is not
  `"openai"`, i.e. by default) produces scenes that are: a vertical two-color gradient backdrop
  per scene kind (`PALETTES`, `invai-backend/src/ai/images/mock.ts:28-82`), a single soft radial
  "light spot," and 2-4 simple square/round colored "prop" shapes placed from a seeded RNG
  (`mock.ts:198-206`), plus a small amount of global noise/falloff to mimic re-render artifacts
  (`mock.ts:221-243`). This is explicitly a stand-in: code comment "shaped like the real model's
  output, so imaging's lock checks see what they will see in production" —
  `invai-backend/src/ai/images/mock.ts:16-17`. There is no mock "photoreal person," no realistic
  room/outdoor photography, no depth or perspective — only flat color blocks.
- Even the real OpenAI provider path is constrained to editing (not fully regenerating) a blank
  garment image with a soft mask, and the result is still re-registered/relit/recomposited by the
  deterministic imaging pipeline above (ADR 0023 §2) — so even with real image generation turned
  on, the *garment* a buyer sees in a template photo (phase A, the majority of images) is still
  the vector-drawn one; only phase B lifestyle scenes would get an AI-drawn environment.
- B-287 (cited above) is direct, reviewed evidence that even the existing pipeline mis-renders
  color fidelity under scene lighting (white tee rendering beige) and lets garment-covered print
  details (hoodie drawstrings) bleed through the print at reduced strength —
  `invai-docs/waves/backlog.md:342`.

### Inferences
- "Looks fake" has (at least) three independent, additive causes in the current build: (1) the
  garment itself is procedural vector line art with painted shading, not a photo or 3D render —
  true even for approved, "real" template photos; (2) phase-B lifestyle backgrounds, by default,
  come from a deliberately crude deterministic mock generator (flat gradients + primitive shapes)
  rather than any photographic or AI-photoreal scene, because the real provider is gated off by
  OI-25; (3) even once real image generation is enabled, the design-lock pipeline intentionally
  overwrites the provider's garment/print-area pixels with the same procedural garment render, so
  realism of the *garment* is capped by the vector-art renderer regardless of the scene provider.

### Gaps
- No garment photography, 3D geometry/mesh, or PBR material system exists anywhere in the three
  repos searched (`invai-imaging`, `invai-backend`, `invai-contracts`); confirmed by file search,
  not merely absent from the modules read.

## AI providers/keys for images, credits/cost tracking, storage/format, and listing-draft image output

### Takeaway
Image generation is fully pluggable and defaults to a **free, zero-cost mock provider**; the real
provider is **OpenAI's `gpt-image-2`** (medium quality), gated behind `IMAGE_GEN_PROVIDER=openai`
+ `OPENAI_API_KEY`, with daily per-shop caps, platform spend caps, and a credit-ledger charge
(10 credits/scene, 1 credit/template image) layered on top. Images live in MinIO/S3 as signed-URL
objects; a listing draft can carry up to 20 total images regardless of channel (a known gap,
B-280).

### Cited Findings
- Provider selection: `getImageProvider(companyId)` returns the mock unless
  `env.IMAGE_GEN_PROVIDER === "openai"` **and** `OPENAI_API_KEY` is set **and** the company is not
  a sample/demo workspace — `invai-backend/src/ai/images/index.ts:27-30`. Comment: "Tests never
  get the real provider: env drops AI keys under NODE_ENV=test" — `index.ts:12-13`.
- Env flags: `IMAGE_GEN_PROVIDER: z.enum(["mock","openai"]).default("mock")` —
  `invai-backend/src/env.ts:96`; `IMAGE_GEN_DAILY_CAP_PER_SHOP` defaults to 30 —
  `src/env.ts:97`; production refuses to boot with `IMAGE_GEN_PROVIDER=openai` and no
  `OPENAI_API_KEY` — `src/env.ts:264-268`; `OPENAI_API_KEY` is forced `undefined` under test env —
  `src/env.ts:327`.
- Mock provider: `mockImageProvider` — `estimateCents: () => 0`, always `costCents: 0` —
  `invai-backend/src/ai/images/mock.ts:286-298`. Deterministic by seeding a PRNG from a SHA-256 of
  (baseImage, mask, prompt text) — `mock.ts:146-151,159`. A test-only drift flag
  (`IMAGE_GEN_MOCK_DRIFT=1`) paints stripes over the protected print area to exercise the
  region-check failure path — `mock.ts:17-19,260-281`.
- Real provider: `createOpenAiImageProvider` calls `openai.images.edit` with the blank base image,
  the mask, the scene prompt, `n: 1`, a fixed provider size, `quality: "medium"`, PNG output,
  opaque background — `invai-backend/src/ai/images/openai.ts:70-91`. Model constant
  `OPENAI_IMAGE_MODEL = "gpt-image-2"`, `OPENAI_IMAGE_QUALITY = "medium"` —
  `invai-backend/src/ai/models.ts:249-250`. Explicit privacy note in the code comment: "Nothing
  about the buyer or the shop is sent: no `user` field, no design pixels, no names" —
  `openai.ts:16`. At most one retry, only on a provider 5xx (not on timeouts, "the call may be
  billed") — `openai.ts:18,66-108`. Refusal detection maps OpenAI moderation/content-policy 400s to
  a distinct `ImageRefusalError` — `openai.ts:35-47`.
- Cost table (list price per output image at medium quality): `gpt-image-2` =
  $0.053 (1024x1024), $0.041 (1536x1024 or 1024x1536) — `invai-backend/src/ai/models.ts:258-263`
  (comment cites OpenAI's "Calculating costs" table as source). Owner-inbox OI-25 restates this as
  "about $0.10-0.11 per image" after a later check and about "$0.60-0.66 per 6-image lifestyle
  set... at most about $3.30/day for one shop at the 30/day cap" —
  `invai-docs/owner-inbox.md:249-254` (status: **open**, owner has not yet decided; default if no
  answer is to keep the mock sample generator).
- Credits: `PHOTO_TEMPLATE_CREDITS = 1`, `PHOTO_SCENE_CREDITS = 10` —
  `invai-backend/src/ai/models.ts:93-94`; charged via `ai_credit_ledger` with a `FOR UPDATE` lock
  guard inside the same transaction the composition is marked charged in (ADR 0023 §5,
  `invai-docs/decisions/0023-listing-photos-pipeline.md:16`); three gating checks before any
  scene job is created/enqueued, in order: `IMAGE_DAILY_CAP_REACHED`, `CREDITS_EXHAUSTED`,
  `AI_SPEND_CAP_REACHED` — `invai-backend/src/ai/images/index.ts:32-44` (function
  `assertImageGenAllowed`/`assertImageGenAllowedWith`).
- Plan credit allotments (monthly AI credits, shared across all AI features not just photos):
  trial 100, starter 500 ($149/mo), growth 2000 ($349/mo), pro 6000 ($699/mo), scale 20000 (custom)
  — `invai-backend/src/modules/billing/service.ts:43-90`. At 10 credits/scene, trial = 10 AI
  lifestyle scenes/month total (shared with every other AI feature on the account); starter = 50;
  growth = 200; pro = 600. Credit top-up packs also exist: `credits_500`, `credits_2000` —
  `invai-backend/src/modules/billing/service.ts:401-402`.
- Storage/format: `invai-imaging` reads/writes S3 (MinIO locally) directly by key; backend only
  ever holds keys, never raw bytes, per `invai-backend/src/integrations/imaging/client.ts:12-13`.
  Output encoding: JPEG Q92, 4:4:4 chroma, sRGB ICC profile embedded, optional XMP; or PNG with a
  hand-inserted XMP `iTXt` chunk (libvips' PNG saver doesn't support XMP) —
  `invai-imaging/app/photos.py:39-41,235-261`. Scene inputs accepted: PNG/JPEG/WebP, 256-4096px per
  side, up to 25MB — `invai-imaging/app/scenes.py:52-55`. Stored scene bases are restricted to
  256-2048px to bound memory before decode (S-54 hardening note) —
  `invai-imaging/app/scenes.py:61-62`.
- Listing-draft image slots: `presetFor(channel, slot)` — slot 0 is each channel's "main" image;
  Amazon slot 0 uses the stricter `amazon_main` preset (2000x2000, white bg required, min fill
  0.85, must be a photo not an illustration), all other Amazon slots use `amazon_alt` (2000x2000,
  min 1000px long side, no white/photo requirement) — `invai-contracts/src/schemas/photos.ts:
  53-59`; `invai-imaging/app/photos.py:55-57`. Hard caps: at most `MAX_PHOTO_COMPOSITIONS = 48`
  template compositions (garments x colors x views) per set, at most
  `MAX_PHOTO_LIFESTYLE_IMAGES = 8` AI scene images per request, and at most
  `MAX_PHOTO_IMAGES_PER_LISTING = 20` images attached to or pushed with one listing draft (used
  identically for every channel today — see B-280 gap above) —
  `invai-contracts/src/schemas/photos.ts:220-224,465,498`.
- Lead/display image: `getSet`'s list response exposes exactly one signed `leadImageUrl` (slot 0
  of the lead composition) per ADR 0023 §4 — `invai-docs/decisions/0023-listing-photos-pipeline.md:
  15`.

### Inferences
- Because credits are a shared AI-wide currency (also spent by listing-text generation, the
  trademark judge, etc.), a shop that leans on AI lifestyle photos will crowd out its monthly
  budget for every other AI feature; the 10x price gap between a template image (1 credit) and an
  AI scene (10 credits) is deliberately steep, consistent with the real per-image cost gap ($0 vs
  ~$0.05-0.11).
- OI-25 being unanswered is the single governing fact for "why real photo generation isn't on":
  it is a reviewed, costed, ready-to-flip feature flag, not a half-built one.

### Gaps
- Did not verify whether `AI_SPEND_CAP_REACHED`'s platform-wide cap value is configured anywhere
  (env var name/value not located in this pass); a cost-review or billing-focused researcher
  should check `invai-backend/src/ai` spend-cap config directly.

## Gang-sheet generation flow (integration points only; nesting algorithm out of scope)

### Takeaway
Gang-sheet generation is a **separate, higher-priority pipeline** from listing photos, living in
the backend's `production` module, which calls two distinct imaging endpoints — `nest` (layout)
and `compose` (pixel rendering with QR order labels) — through the same typed `imaging` client
used by the photos module. ADR 0023 explicitly notes photo-render jobs run "at a lower priority
than gang-sheet compose" on the shared render queue, confirming the two pipelines share
infrastructure but gang sheets win contention.

### Cited Findings
- Integration call sites: `invai-backend/src/modules/production/sheets.ts:317` and `:732,841`
  call `imaging.nest(nestRequest(...))`; `sheets.ts:579` calls `imaging.compose({...})`. (Full
  nesting-algorithm detail intentionally not pursued here — out of this research's scope per the
  assignment.)
- Shared client/module: both gang-sheet and listing-photo calls go through
  `invai-backend/src/integrations/imaging/client.ts`, which documents itself as the "Typed HTTP
  client for invai-imaging... All file references are S3 keys" — `client.ts:9-13`. Listing-photo
  methods (`mockup`, `photo.palette/templates/render/zip/sceneBase/sceneComposite`) are added
  methods on this same client — `client.ts:438-514`.
- Explicit priority ordering: "`createSet` only creates rows and enqueues one render-queue job per
  composition **at a lower priority than gang-sheet compose**" —
  `invai-docs/decisions/0023-listing-photos-pipeline.md:17`.
- Imaging-side memory/throughput budgets apply to both pipelines generically (peak RSS, decode
  pixel cap) per the `imaging-change-with-budget` skill description and B-278's RSS finding for
  photo template rendering (570-700MB across a 16-template set) — a nesting/compose-focused
  researcher should separately verify gang-sheet compose's own RSS budget, which this pass did not
  measure.

### Inferences
- The shared render queue and shared imaging client mean a backlog in gang-sheet compose (e.g. a
  large print run) could delay listing-photo renders, by design (lower priority), but the reverse
  is prevented by the same priority ordering.

### Gaps
- Nesting algorithm internals, QR label composition detail, and gang-sheet compose's own
  resource budget are explicitly out of scope for this research task ("another researcher covers
  nesting algorithms") and were not investigated beyond the two call-site line numbers above.

## Billing/plans: cost of image generation mapped to plans

### Takeaway
See the credits section above for the full plan table; restated here for the billing angle: five
plans (trial/starter/growth/pro/scale) each carry a monthly AI-credit allotment that is the single
lever controlling how many AI lifestyle scenes (10 credits each) or template photos (1 credit
each) a shop can generate before paying for a top-up pack or hitting `CREDITS_EXHAUSTED`.

### Cited Findings
- Plan catalog (`PLAN_CATALOG`) with `aiCreditsPerMonth` per plan: trial 100 ($0/mo), starter 500
  ($149/mo), growth 2000 ($349/mo), pro 6000 ($699/mo), scale 20000 ($0 listed / custom) —
  `invai-backend/src/modules/billing/service.ts:43-90`. Self-serve plans are starter/growth/pro —
  `service.ts:392-396`. Credit top-up packs: `credits_500` -> 500 credits, `credits_2000` -> 2000
  credits — `service.ts:401-402`.
- Pricing hypothesis (not yet owner-decided for small shops): "$149 / $349 / $699 per month for
  mid and large shops... small shops pay $49-149/month [per research]. The PM must decide the
  small-shop entry plan through a pricing-experiment before public launch." —
  `invai-docs/product/scope.md:74-75`.
- Usage metering: `aiCredits: meter(u.aiCredits, plan.aiCreditsPerMonth)` tracks used-vs-limit per
  billing cycle — `invai-backend/src/modules/billing/service.ts:304`; the ledger-based "used"
  figure is the max of the ledger sum and a cached meter row — `service.ts:221-251`.
- Credit math at current prices: trial (100 credits) = 10 AI scenes or 100 template photos per
  month (shared with all other AI features on the account); starter (500) = 50 scenes; growth
  (2000) = 200 scenes; pro (6000) = 600 scenes; scale (20000) = 2000 scenes — derived directly from
  `PHOTO_SCENE_CREDITS = 10` / `PHOTO_TEMPLATE_CREDITS = 1` (`ai/models.ts:93-94`) against the plan
  table above.
- Real-dollar cost per plan's worth of AI scenes, using OI-25's updated $0.10-0.11/image estimate
  (`invai-docs/owner-inbox.md:252`): trial's 10 scenes/mo would cost InvAI about $1.00-1.10 at
  OpenAI's real price if fully consumed (currently $0 because the mock provider is default);
  starter's 50 scenes ~$5-5.50/mo; growth's 200 ~$20-22/mo; pro's 600 ~$60-66/mo — **note**: these
  are `Inference`-labeled projections from the cited unit price and plan credit counts, not a
  figure stated directly in any one source.

### Inferences
- At today's credit price (10 credits/scene) and OpenAI's real per-image cost (~$0.10-0.11), the
  platform's AI-photo-scene margin is wide if credits are priced into the subscription
  (e.g., pro's $699/mo plan "covers" at most ~$66 of real OpenAI image spend if a shop used only
  scene images and nothing else from its AI credit pool) — but credits are shared across every AI
  feature, so this is a ceiling, not a typical cost.

### Gaps
- No `cost-review` or `unit-economics` artifact specific to listing-photo image generation was
  found in this pass (the `cost-review` skill exists but no run output was located under
  `invai-docs`); a dedicated cost-review pass would need to confirm real-world credit consumption
  mix once a pilot uses the feature, and locate the platform-wide `AI_SPEND_CAP` config value.
