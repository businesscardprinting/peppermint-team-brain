# ACRYLIC-INV-1 · Acrylic & clear wedding invitations page (upgrade in place) · Lovable prompt

Sent by Cowork (Austin chat), 22 Oct 2026. BUILD only, no publish. New job, not a follow-up to anything queued.

---

ACRYLIC-INV-1 (new job, not a follow-up). BUILD only. Do not publish.

## Goal
Turn our existing page `/wedding-invitations/acrylic-wedding-invitations` into the best acrylic and clear wedding invitation page on the web: live prices, real product imagery, honest production facts, and FAQ that answers what buyers search. Upgrade it at the SAME URL (it already exists; do not create a second page). This is our first clear-invitation product line.

## The product (three builds, all 5 x 7 in portrait, rounded corners, one design, one side)
1. **Clear rigid, real foil** (our pick, default selection): 1.5 mm crystal-clear rigid plastic, hot foil stamped. Default foil Matte Bronze 174M; any foil from our foil library.
2. **Frosted, real foil**: 0.76 mm frosted semi-translucent plastic (bank-card thickness), hot foil stamped, same foil choices.
3. **Clear acrylic, metallic gold ink**: 2 mm cast acrylic with polished edges, wording printed in metallic gold ink (ink, not foil). The heaviest, most glass-like piece.

Included on every build: layout and typesetting from the couple's wording, digital proofs until they approve. Turnaround: "About 4 weeks from proof approval."
Builds 1 and 2 need a custom cutting die for the size: **one-time $450, included in the first-order price, reorders skip it.** Show that as one plain line under those two builds.

## Prices (USD, ground shipping in the continental US included)
Create table `product_price_ladders` (if a similar table already exists from MAJESTIC-PAGES-1 or DATA-LAYER-1, reuse it instead) with rows keyed `product_slug='acrylic-wedding-invitations'`, `option_key`, `qty`, `price_cents`, `includes_setup_cents`, `active`. Owner-only edit in admin (RLS: public read of active rows, owner write). Seed:

| option_key | 250 | 350 | 500 |
|---|---|---|---|
| clear-1-5-foil (includes $450 die) | 167500 | 194500 | 224500 |
| frosted-0-76-foil (includes $450 die) | 164500 | 189500 | 214500 |
| clear-acrylic-2-gold-ink | 234500 | 294500 | 409500 |

Smaller runs (50, 100, 150) show the row with "Get my exact price" (prefilled quote request: build, quantity, foil, wedding date field), because we don't have a live price for them yet. Never invent a price for them.

## Buy box
- If MAJESTIC-PAGES-1's shared `ProductConfigurator` exists in the codebase when you get to this, use it (Custom state, live price from the table). If it doesn't exist yet, build a small buy box on this page with the same behaviour and leave a TODO comment to migrate it.
- Choices: build (3 thumbnails), foil colour (builds 1–2 only; link to our foil library), quantity (50/100/150/250/350/500). Price updates live. Price per invitation shown small under the total.
- Primary button: **"Order this"**. Behind a flag `acrylic_instant_checkout` (default OFF): when off, it opens our existing custom quote/order request prefilled with build, quantity, foil and price, and says "We'll confirm your order and send your proof." No new Stripe products in this job.
- Under the button, the standard reassurance (same as the 22 Oct one-page override): a person checks every file; a digital proof; nothing goes to press until you approve.
- Shipping line, once, calm: "Free ground shipping in the continental US. International shipping is calculated at checkout." and "Faster shipping shortens the time in transit. Production time stays the same."
- No urgency language anywhere (no "rush", countdowns, "last-minute", "need it fast").

## Images (attached: 5 files)
Put them in `public/images/acrylic-invitations/`, serve as responsive WebP with JPG fallback, lazy-load all but the hero, explicit width/height.
- `acrylic-invitation-hero-wide.jpg`: page hero (headline sits in the empty dark right third on desktop; stacked below the image on phones).
- `acrylic-invitation-three-builds.jpg`: the three builds side by side (left clear 1.5 mm foil, middle frosted foil, right 2 mm acrylic gold ink). Use above the build choices.
- `acrylic-invitation-bronze-foil-macro.jpg`: build 1 / 2 detail.
- `acrylic-invitation-gold-ink-macro.jpg`: build 3 detail.
- `acrylic-invitation-three-builds-alt.jpg`: gallery.
Every image gets a caption pill "AI concept render" (same component as QUOTE-TRUST-1 if it exists) and real alt text, e.g. "Clear acrylic wedding invitation with metallic gold script on a black stone plinth". Backgrounds behind media are rich black #0a0a0a.

## Page copy (use as written; our voice: plain, short, teaches one fact, no hype)
**H1:** Acrylic Wedding Invitations
**Sub:** Clear and frosted invitations with real foil or metallic gold. 5 x 7, rounded corners, typeset from your wording.

**Section: Three ways to make it**
- Clear 1.5 mm, real foil. Our pick. See-through, stiff in the hand, and the foil is a true metal film, not ink.
- Frosted 0.76 mm, real foil. Lighter and softer. Foil reads strongest on frost because the surface behind it is solid.
- Clear 2 mm acrylic, metallic gold ink. The heaviest and most glass-like, with a polished edge. Ink instead of foil, so the gold is a little flatter.

**Section: What to know before you order** (short paragraphs)
- Gold on clear needs something behind it. On a clear panel any gold reads as an outline against whatever sits behind, so a cream envelope, a vellum wrap or a box liner does a lot of the work. Frosted fixes this on its own.
- Foil is on or off. No gradients and no tints. Keep the smallest text around 10 pt and skip hairline scripts.
- Each panel ships with a protective film on both sides. Your guests peel it off; it keeps the surface free of scratches in the post.
- These are made to order. Your wording, your layout, a digital proof, and nothing prints until you approve it.

**Section: Weight and postage** (small table)
| Build | Weight per panel (approx.) |
|---|---|
| Frosted 0.76 mm | 24 g (0.9 oz) |
| Clear 1.5 mm | 47 g (1.7 oz) |
| Clear acrylic 2 mm | 53 g (1.9 oz) |
Copy under it: "Add your envelope and any inserts. In the US, rigid invitations count as non-machinable, so the post office adds a surcharge to each stamp; ask them to hand-cancel. In the UK, a single panel in a stiff envelope usually goes as a Large Letter. Weigh one finished invitation at the counter before you buy stamps."
(Don't print postage prices on the page; they change. Weights are physics and stay.)

**FAQ** (render as accordion + FAQPage JSON-LD):
1. How much do acrylic wedding invitations cost? → Prices are live above for 250, 350 and 500. They include typesetting, proofs until you approve, and ground shipping in the continental US. For 50 to 150, tap "Get my exact price".
2. What's the difference between acrylic and clear plastic? → Acrylic is the heavier, glass-like option with a polished edge. Our 1.5 mm clear plastic is lighter, still rigid, and takes real hot foil. Frosted plastic is thinner and semi-translucent.
3. Can you foil stamp on clear acrylic invitations? → Our foil builds are on clear and frosted plastic, where the foil bonds cleanly. Our 2 mm acrylic build uses metallic gold ink.
4. What thickness should I choose? → 0.76 mm is bank-card thin and light to post. 1.5 mm is stiff and feels substantial. 2 mm is the heaviest and most glass-like.
5. Can I mail acrylic invitations? → Yes. Use a stiff envelope, expect a non-machinable surcharge in the US, and ask for hand-cancelling. See the weight table.
6. How long does it take? → About 4 weeks from proof approval. Faster shipping shortens transit, not production.
7. Can you design it for us? → Yes. Send your wording, or a design, or a photo of something you like. Layout and typesetting are included; you get a digital proof before anything prints.
8. Do you also make RSVP cards, menus or place cards in acrylic? → Yes, ask us. Matching pieces are quoted with your invitations.

**Closing line + CTA:** "Send us your wording and your date. We'll do the rest." → button to the prefilled quote ("Get my exact price").

## SEO / AEO / LLM
- Title: "Acrylic Wedding Invitations | Clear & Frosted, Real Foil | Print Peppermint" (≤ 60 chars if possible; trim the brand if needed). Meta description ~150 chars: "Clear and frosted acrylic wedding invitations with real foil or metallic gold. 5 x 7, rounded corners, live prices, proofs before printing."
- Canonical = this URL. Keep the slug. Fix the old thickness list (it listed "1/8 inch" and "3mm", which are the same thing): the page now lists only our three builds.
- JSON-LD: Product with `AggregateOffer` (lowPrice 1645.00, highPrice 4095.00, priceCurrency USD, offerCount 9) built from the table; FAQPage; BreadcrumbList (Home › Wedding Invitations › Acrylic Wedding Invitations). No AggregateRating unless 3+ real matching reviews exist (policy).
- Use the synonyms naturally once each in body copy or FAQ: clear wedding invitations, frosted acrylic invitations, plexiglass / perspex / lucite (one line: "also called plexiglass, perspex or lucite invitations"), acrylic wedding invites.
- Add to `llms.txt` and the sitemap; link from the `/wedding-invitations` hub (one tile in the existing grid; do not restyle the hub) and from the foil library page if there's a "used on" area.
- Add this page to the cannibalisation registry as the owner of "acrylic wedding invitations", "clear wedding invitations", "frosted acrylic invitations".
- Lighthouse on the preview at 390 px: LCP image preloaded, CLS 0.

## Brand rules
Premium-first-impression policy applies: no "from $X" in the hero, prices live only in the buy box and price table. No vendor names, countries, factory or freight words anywhere, including alt text, file names and JSON-LD. No "Chenhui" next to foil codes (show code + our name only). No em dashes in copy.

## Do NOT change
Pricing anywhere else, Stripe, checkout, the quote builder, MAJESTIC-PAGES-1 files beyond reusing the configurator, QUOTE-TRUST-1 components beyond reusing the render pill, the `/wedding-invitations` hub layout, any other product page.

## Report back
Files changed, the migration name, the seeded rows (select them), whether you used ProductConfigurator or the local buy box, screenshots at 1440 and 390 (light + dark), Lighthouse numbers, and the rendered JSON-LD.
