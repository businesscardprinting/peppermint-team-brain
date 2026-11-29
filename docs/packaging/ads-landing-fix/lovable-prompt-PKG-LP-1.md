# Lovable Prompt: PKG-LP-1 — Packaging landing pages that convert paid clicks (box pages + hang tags)

> **Context.** Our Google Ads campaign "Packaging & Hang Tags" spent $226 in 30 days and produced 0 quotes, 0 sample kits, 0 orders. 53 ad sessions landed on `/boxes/rigid-boxes` with a 5 s median visit, 0 CTA clicks and **0 scroll events**. Checked 12 Nov in code and data:
> 1. **Tracking gap, not (only) bored visitors.** `PageSystemTracker` (scroll_depth / cta_click / sample_pack_click / consult_click) is mounted page by page and is **missing** on every box page, `/packaging`, `/hang-tags`, `/gift-tags`, `/postcards-flyers/postcards` and others. `ads_click_funnel.max_scroll_depth` is null on all of them, so we can't see what ad visitors do.
> 2. **No low-friction first step for a box buyer.** The rigid hero's buttons are "Design your box in the Studio", "Get the $8 sample kit" (built around business cards) and "Talk to a person". Nobody who just searched "custom mailer boxes" wants to open a design studio first. The quote form is a full form on another page.
> 3. **Copy/SEO defects:** rigid page section "Fixed-price magnetic boxes" + the line "Fixed-price magnetic boxes live on the magnetic boxes page" — the magnetic page is quote-only, so this contradicts itself. `/boxes/mailer-boxes`, `/boxes/product-boxes` and `/boxes/magnetic-boxes` render **no H1**. Mailer and product pages use the default OG image and the site-default twitter:title/description.
> 4. Quote-only mailer and product box pages say "Free shipping within the continental US" while the price is still confirmed by a person; until those rows go live as fixed prices, the shipping line must not promise more than the quote does.
>
> Goal: a box searcher lands, sees the box, and can get a price in under 30 seconds without leaving the page; every step is measured.

**Design quality directive:** Stripe-checkout calm. One dominant action per viewport. The quick-quote card should feel like a buy box, not a contact form. Premium-first (no sale language, no countdowns, no new price anchors in the hero). Use existing tokens and page-system primitives only.

---

## What to build

1. **Global tracker:** mount `PageSystemTracker` once for every public page (in `Layout` or the root route), idempotent, so every page reports scroll and CTA events.
2. **`BoxQuickQuote` card:** a shared, inline 4-field "Get a price today" card used above the fold on the four box pages (rigid, magnetic, mailer, product) and on `/boxes`. It creates a normal quote request through the **existing** quote intake.
3. **Hero CTA order on box pages:** primary = Get a price (scrolls/focuses the card, or the card sits in the hero); secondary = Studio; text link = Talk to a person. Sample kit moves out of the hero to a quieter line lower down, reworded for box buyers.
4. **Fixes:** remove the fixed-price contradiction; H1 + OG/twitter metadata on mailer, product and magnetic pages; shipping line on quote-only box pages.
5. **Hang tags:** tracker only (page converts on its own cart; don't redesign it) plus the sample-kit line check below.

---

## Part 0 — Verify first (report what you find before editing)

- Find how `/custom-quote` submits today (component, edge function or insert, the table `quote_requests`, which columns carry `sku`, `title`, `spec`, `qty`, `source_page` / `quote_origin`, and how first-touch attribution — gclid / gad_campaignid / landing page — is attached). **Reuse that exact path.** Do not create a new table, edge function or intake.
- Find where `submit_success` is emitted for the quote form (it feeds `ads_click_funnel.submit_successes`). The quick quote must emit the same event.
- Find the shared layout used by the staged packaging product pages (mailer, product boxes — the ones rendering "Choose your size" + "Get this priced") and why the title is not an `<h1>`.
- List every public page that mounts `<PageSystemTracker />` today (≈30 files) and every page that doesn't, under `/boxes`, `/packaging`, `/hang-tags`, `/gift-tags`, `/shopping-bags`, `/labels`, `/stickers`, `/postcards-flyers`, `/letterhead`.

**No database migration in this job.** If you believe one is needed, stop and tell me instead. (Reason: on 12 Nov a build whose edge functions read parked columns took every quote page down for an hour.)

---

## Part 1 — Tracker everywhere, exactly once

- Mount `PageSystemTracker` once at the public layout/root level so it runs on every public route and re-arms on client-side navigation (scroll marks reset per page view, keyed on pathname).
- Add a module-level guard so a second mount (the ~30 pages that already include it) is a no-op; then remove the per-page `<PageSystemTracker />` lines so there's one source. `src/pages/Index.tsx` has its own inline scroll tracker: make sure the homepage doesn't now emit scroll_depth twice (keep one).
- Exclude `/admin`, `/vendor`, portal and auth routes (staff/customer areas aren't marketing pages).
- No new event names. Same consent handling as today.

## Part 2 — `BoxQuickQuote` (shared component)

Location: `src/components/shared/BoxQuickQuote.tsx`, data-driven per page (no hardcoded prices in JSX).

```
┌───────────────────────────────────────────────┐
│ Get a price today                              │
│ A person prices it, usually the same day.     │
│                                               │
│ Box   [ Magnetic gift box ▾ ] (preset/page)   │
│ Size  [ 7 × 5 × 2 in ▾ | Custom: L × W × H ]   │
│ Qty   ( 100 ) ( 250 ) ( 500 ) ( 1,000 ) (other)│
│ Need by [ date, optional ]                    │
│ Email [ you@company.com ]                     │
│                                               │
│ [ Get my price ]                              │
│ Free proof · nothing prints until you approve │
└───────────────────────────────────────────────┘
```

- **Fields:** box style (preselected by page; options rigid two-piece, shoulder-neck, magnetic, mailer, product/tuck box), size (the page's standard sizes as chips/select from the existing catalog data + "Custom" with three inch inputs), quantity chips (100/250/500/1,000/other), optional need-by date, email (required). Optional one-line "What goes inside?" text input collapsed behind "+ Add a note" (keep the card short on mobile).
- **Submit:** through the existing quote intake (Part 0), with `title`/`spec` built from the selections, `sku` when a standard size maps to a staged PKG-* sku, quantity, need-by in the notes, and `source_page = 'quick-quote:' + pathname` (or whatever existing column carries the page source). Attribution must be attached exactly as the full form does. Logged-out users OK (same as the full form).
- **After submit:** inline success state in the card ("Got it. A person will send your price to {email}, usually the same day. Want to add artwork? [Upload files]" linking to the created quote's existing upload/thread flow if one exists; otherwise to `/custom-quote` prefilled). No redirect.
- **Events:** `cta_click` with `data-cta-id="box-quick-quote-open"` when focused/opened; on success emit the same `submit_success` event the full form emits, plus property `form: 'box_quick_quote'`.
- Validation: email format; custom size needs all three numbers; qty > 0. Errors inline, calm, no red banners. Disable the button while sending; network failure → inline "Couldn't send. Try again, or email info@printpeppermint.com." (only on failure).
- Spam: reuse whatever protection the full form uses (honeypot/turnstile). Don't add a new provider.
- Mobile first: on a 390 px screen the card's first field is visible without scrolling on rigid and magnetic pages (place it inside or directly under the hero).

## Part 3 — Box page heroes and copy

Pages: `/boxes`, `/boxes/rigid-boxes`, `/boxes/magnetic-boxes`, `/boxes/mailer-boxes`, `/boxes/product-boxes`.

1. **Hero actions:** primary "Get a price" (dark), which is the quick-quote card on desktop (right column or under the lead) and scrolls to/focuses it on mobile; secondary "Design your box in the Studio"; text link "Talk to a person" (`/book`). One primary per viewport.
2. **Sample kit:** remove it from box heroes. Keep one line lower on the page (near FAQ or the final CTA), reworded honestly: "Choosing a foil or wrap colour? Our {{price:sample-kit}} swatch kit has every foil we stock and our papers, with {{price:sample-credit}} back on your order. The box itself is checked on a prototype before the run." Use the existing price tokens, not literals. Keep the final-CTA section's sample button only if it isn't the first CTA there.
3. **Rigid page fixed-price section** (`RigidBoxesPage.tsx` line ~24): rename the label to "Standard magnetic sizes" (no "fixed-price"), keep the `StagedFromCards`, and replace the sentence "Fixed-price magnetic boxes live on the … page. Everything else here is quoted to your product." with "Standard sizes are priced the same day. Any other size is drawn and quoted to your product." Check `/boxes/magnetic-boxes` and `/boxes` for the same "fixed-price" wording and fix it the same way. (Nothing on box pages may say "fixed price" or show an Add to cart until the staged PKG-* rows are live — Austin's gate.)
4. **H1:** mailer, product and magnetic pages get one real `<h1>` (fix it in the shared staged-product layout if that's the cause, so every staged packaging page gets it). Suggested: "Custom foil-stamped mailer boxes", "Custom foil-stamped product boxes", "Custom magnetic gift boxes". Exactly one H1 per page.
5. **Meta:** mailer and product boxes get their own OG/twitter title + description (reuse the page's meta description) and an og:image from an existing packaging photo already in the image registry (no new images, no stock). Twitter tags must match the page, not the site default.
6. **Shipping line on quote-only box pages** (mailer, product boxes, and any staged packaging page that shows "Priced on a quick quote"): replace "Free shipping within the continental US." with "Shipping to the continental US is included in the price we confirm." Rigid/magnetic freight wording stays as is. Don't touch the shipping line anywhere else on the site (business cards, hang tags with a live cart, etc.).

## Part 4 — Hang tags

- Tracker only (Part 1). No layout change. Confirm the hero "Add to cart" buttons carry `data-cta-id` / `data-cta-pos` so cart clicks show up as CTA clicks; add them if missing.

---

## Edge cases

1. Visitor arrives with `?gclid=…&gad_campaignid=…` and submits the quick quote on the landing page: the quote carries the same attribution as a full-form quote would.
2. Visitor navigates rigid → magnetic in the SPA: scroll marks reset; no duplicate events from the old page.
3. A page that still has a local `<PageSystemTracker />` after your sweep: guard makes it a no-op (no double events).
4. Custom size with decimals ("7.25") and metric input ("180 mm"): accept decimals; if a unit is typed, keep the raw text in the spec, don't convert.
5. Same email submits twice within a few minutes from the quick quote: rely on the existing duplicate/merge handling; don't build a new one, but don't block the second submit either.
6. Translated routes (es/fr/de/it/pt/nl): card strings go through the existing i18n extraction; layout must not break with longer German labels.
7. JS slow/failed: the "Get a price" button is a real link to `/custom-quote?…prefilled` so it still works before hydration.
8. Edge cache: the card must not render per-user content in server HTML (anonymous HTML is edge-cached for US visitors).

## Build sequence

1. Part 0 report (findings only, then continue — no migration).
2. Global tracker + guard + remove per-page mounts; verify one scroll_depth stream on `/`, `/business-cards/foil`, `/boxes/rigid-boxes`.
3. `BoxQuickQuote` wired to the existing intake + events.
4. Box page heroes, sample-kit line, contradiction copy, H1, meta, shipping line.
5. Hang tags CTA attributes.
6. Tests: (a) submit the quick quote on `/boxes/mailer-boxes?gclid=TEST_PKGLP1&gad_campaignid=24297002637` in preview → a `quote_requests` row with that attribution and `quick-quote:` source exists, and `ads_click_funnel` shows submit_successes = 1 for that session; mark/clean the test row as `is_test` or delete it afterwards; (b) scroll events fire on rigid, magnetic, mailer, product, `/boxes`, `/packaging`, `/hang-tags`; (c) exactly one `<h1>` on each box page; (d) no text "fixed-price magnetic" anywhere in `src/`; (e) mobile 390 px screenshot of rigid and mailer heroes showing the card's first field.
7. Run the full build (`bun run build`, including the prebuild guards and llms.txt generation) and fix until it passes. Write a short report to `docs/pkg-lp-1-report.md`.

## Do NOT change

- The full `/custom-quote` form, its fields and its intake logic (reuse only).
- Prices, the catalog/registry, staged PKG-* rows (stay staged), Merchant feed, Stripe/checkout.
- Hang-tag page layout and its cart.
- Business-card pages beyond removing the duplicate tracker line.
- Edge cache rules, Cloudflare, or any edge function's schema reads.
- Admin, portal, vendor pages.
- No new tables, columns, migrations, cron jobs or AI calls ($0/day).
- Firewall: no vendor names, costs, production location or freight routes in any copy.

## Future (NOT building now)

- Taking PKG-* mailer/product/magnetic rows live with Buy Now (waits on Austin's prices + photos).
- Packaging-specific first step (paid prototype credit or a packaging swatch pack) — Austin's decision.
- Ad-specific landing variants per keyword group.
