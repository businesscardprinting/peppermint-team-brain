# Packaging & Hang Tags: make paid traffic convert (kickoff)

Owner: a new dedicated chat. Opened 12 Nov 2026 from the Google Ads review (Austin: "we need to kick that off, probably in its own dedicated chat").
Read first: `claude/google-ads/lessons.md`, `claude/google-ads/00-status.md`, `claude/buy-now/01-buy-now-everywhere-status.md`, `claude/packaging/packaging-bible/00-status.md`, `claude/agent-ops/standing-overrides.md`.

## Austin's direction (12 Nov, evening) — read this first
- **Hang tags first, boxes second.** "Hang tags are basically super fancy business cards with holes in them, so we're super ready." Push hang tags with a realistic budget. Boxes are new: vendors, design know-how and pricing are still being learned.
- **Boxes go to the quote form until the pages are finished.** "Nothing to buy. We need to drive them to the quote form."
- **Prototype offer: about $250, only once the customer has a quote and is confident they'll go ahead.** Never as a first step or an ad offer. (Rule recorded here and in `claude/google-ads/lessons.md`.)
- Austin fixes the hang tags and packaging product pages with the dev work on 13 Nov morning. This chat owns the plan below; coordinate with that dev work, don't duplicate it.

## Ad changes already made (12 Nov, Google Ads chat)
- Box ads (ad group Rigid & Luxury Boxes 199350797886, ads 826369757226 + 830488225612): final URL → `https://www.printpeppermint.com/custom-quote?product=boxes`. Under Google review.
- Paused "custom printed boxes" PHRASE (110494162), the biggest box spender ($105 / 30 d, 0 conv, budget-shopper intent).
- Campaign budget $9.20 → **$20/day**, meant mainly for hang tags.
- Added 8 hang-tag keywords to Hang Tags 206283929648: custom clothing tags, hang tags with logo, custom tags for clothing, jewelry hang tags, cotton hang tags, thick hang tags, custom product tags (PHRASE); clothing hang tags (EXACT). Hang tag ads still land on /hang-tags (it has a cart).
- Watch: both ad groups share one Maximize Clicks budget. If boxes still take most of the spend by ~19 Nov, split Hang Tags into its own campaign.

## Why this exists
Austin wants to grow packaging. Packaging quote requests rose to 16 in October (1–5/month before), but none came from ads. Campaign **PP | Packaging & Hang Tags (US/CA)** 24297002637, Maximize Clicks (max CPC $12):

| Last 30 days (13 Oct–11 Nov) | Number |
|---|---|
| Spend | $226 (at $9.20/day) |
| Quote forms tied to the campaign (our DB) | 0 |
| Sample kits / paid orders | 0 / 0 |
| Ad sessions since 5 Nov (`ads_click_funnel`) | 64: /boxes/rigid-boxes 53, /hang-tags 12 |
| Median time on site | rigid boxes 5 s, hang tags 1 s |
| CTA clicks / scroll on /boxes/rigid-boxes | 0 CTA clicks, **no scroll events recorded at all** in 53 sessions |

**Conversion = a quote form, a sample-kit order or a paid order** (Austin, 12 Nov).

## Diagnosis
Both landing pages are well written and honest (scraped 12 Nov). The problems:

1. **Box keywords landed on the wrong page.** All 10 sent people to /boxes/rigid-boxes ("most projects land around $1,400–$2,000", ~100 minimum, quote-only). That fits "custom rigid boxes", not "custom printed / product / mailer boxes". Now routed to the quote form (above). Once pages are finished, split into Rigid/Magnetic, Mailer and Product-box ad groups with their own pages.
2. **Packaging has nothing to buy.** /hang-tags has real Buy Now (Signature $249/100, Atelier $675/250, Standard from $119). Box pages are quote-only; the BN-4r fixed-price rows (product boxes S/M/L, mailers S–XL, magnetic) are staged, not live, and have no photos. The rigid page wrongly says "Fixed-price magnetic boxes live on the magnetic boxes page". /boxes/mailer-boxes has no H1 and the default OG image.
3. **Visitors may leave before the page loads.** Median 1–5 s and zero scroll events on /boxes/rigid-boxes. Either slow on mobile ad clicks (gclid misses the Cloudflare edge cache) or scroll tracking doesn't fire on that template. Check both first.
4. **The $8 sample kit doesn't fit box buyers** (it's built around business cards). For boxes, the paid prototype (~$250) belongs after a quote, per Austin. Box pages and ads should lead with "send your size, get a price".
5. **Hang tags haven't had a real test** (12 sessions). Now funded; judge at ~100 clicks. Check hang tags, inserts and seals are in the Merchant feed so Shopping carries them.

## Plan
1. **Measure** (½ day): mobile speed on `/boxes/rigid-boxes?gclid=test` and `/hang-tags?gclid=test` vs clean URLs; confirm scroll/CTA events fire on both templates.
2. **Quote form for boxes:** make sure `/custom-quote?product=boxes` pre-selects boxes and asks for product size, quantity and date first. Tracked as a conversion in `ads_click_funnel`.
3. **Hang tags page** (with Austin's 13 Nov dev work): fast first screen, price + cart visible above the fold on mobile, a "quote for custom shapes/backs" path.
4. **Box pages** (with the same dev work): H1 + OG on mailers, remove the magnetic contradiction, "send your size" quick-quote above the fold, prototype mentioned only as a post-quote step.
5. **Ads after the pages are done:** split box ad groups to their matching pages; consider a separate Hang Tags campaign if boxes eat the shared budget.
6. **Judge on 2 Dec and at ~300 clicks:** quotes + kits + paid per $ spent, by ad group.

## Decisions still open (Austin)
- Prices and photos for the staged packaging Buy Now rows. Default if silent: boxes stay quote-only.
- Exact prototype price and what it credits (Austin said "$250 or something like that"). Default: $250, credited to the order, offered only after a quote.

## Guardrails
- Firewall: no vendor names, costs, production location or freight routes on any page.
- Claims allowed in ads/pages: see "Ad copy claims allowed" in lessons.md. Not verified: free shipping on boxes/tags, magnetic boxes as fixed price, "from $X" box prices until the rows are live.
- Every Lovable send is logged in the day's command-center send log. Close the chat by updating `claude/packaging/ads-landing-fix/00-status.md`.

## Success = by mid-December
Hang tags: at least 1 conversion (quote, kit or sale) per ~$60 of spend. Boxes: every box click reaches the quote form, and box quotes from ads start showing up in the DB.
