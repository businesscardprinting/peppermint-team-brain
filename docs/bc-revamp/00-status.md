# Business-cards section revamp: status (2 Oct 2026, ~03:00 Berlin)

Austin asked for a swarm audit-and-polish of the whole business-cards section: the /business-cards hub, the subcategory hubs, /luxury-business-cards and the single product pages. Audits ran on the Lovable preview (HEAD), not the live site, because live is old code and R02/R03 had already rebuilt the hub and foil on preview.

## Sent to Lovable (BUILD, no publish). All queued behind R07–R14 and the other chats' jobs, in this order

| Job | What | Message id | Spec |
|---|---|---|---|
| BC-1 | Design contract: plinth surfaces (fixes dark bands turning light in dark mode), 12px wells, type tokens, coral CTA contrast, option tiles, shared HubHero + HubTile, product kit restyle | umsg_01m3x1qy8zf3va35cvcjy7s37h | https://d2ol7oe51mr4n9.cloudfront.net/user_351ha6yt89GsFn7MyJYDu9ug765/9cb933f4-0a38-46e2-a01b-932f195e9455.md |
| BC-2 | /business-cards hub: ~14 blocks (was ~16 screens), plinth hero H-1, 6 featured real-client tiles + text index, Standard vs Custom, classic rail with 9 distinct shots (C-1…C-9), also on /classic and the 9 classic product heroes | umsg_01m3x1rkd1ffpammdsajy9q7d1 | https://d2ol7oe51mr4n9.cloudfront.net/user_351ha6yt89GsFn7MyJYDu9ug765/e2c26d51-0986-417e-b3cf-bd384597408e.md |
| BC-3 | Every subcategory hub on one template: text first, H1, price, CTA in the first phone screen; image capped; old light images out | umsg_01m3x1ryskfevbt08zbkwwgkrk | https://d2ol7oe51mr4n9.cloudfront.net/user_351ha6yt89GsFn7MyJYDu9ug765/6b9d4f4b-0625-42c0-bb77-0b89f6178e63.md |
| BC-4 | Luxury pillar: 9 AI/invented-brand images → real case studies; raised UV on soft touch (X-2); NFC unblurred (L-4); 11 "Production simulation" captions removed; copy truth fixes | umsg_01m3x1smwnedma1vgxtzcw8tfb | https://d2ol7oe51mr4n9.cloudfront.net/user_351ha6yt89GsFn7MyJYDu9ug765/bd97f1b1-6395-4651-8fbe-152806488d85.md |
| BC-5 | All BC product pages: one head per URL (productHead), Product offers from live ladders (no typed $599), FAQPage = visible FAQ, crumbs, truth wording, Mini 3.5×1.5, new default OG (replaces the NBA card), llms.txt | umsg_01m3x1t25je37rk9h6hcyx84p1 | https://d2ol7oe51mr4n9.cloudfront.net/user_351ha6yt89GsFn7MyJYDu9ug765/d8aa0395-2888-4b33-9dd2-c9561e7a9748.md |
| BC-6 | Custom Hot Foil flagship: data-driven configurator, rule fixes (no emboss on silk, edge foil + rounded corners allowed, edge-foil colour to cart), new plinth paper × foil swap set (cotton/silk/black/navy/kraft × 6 foils), 12px well, Page System blocks, tilt/light sweep | umsg_01m3x1tfjhfq280d479n3fye48 | https://d2ol7oe51mr4n9.cloudfront.net/user_351ha6yt89GsFn7MyJYDu9ug765/752dc3db-376c-4044-a7de-7dce9e26303d.md |

## Key audit findings
- Sharp vs rounded: 12px rounded wells on the near-black plinth (homepage, case studies and new hubs already use it). The old product kit is 2px.
- The Page System's "dark" bands invert to bone in dark mode; the coral CTA fails contrast in dark mode (BC-1).
- The hub was ~14,400px on desktop and ~28,000px on phone: 16 product tiles, ~70 links, the sample pack 6×; 8 of 23 images still old light shots.
- The foil, black and metal heroes put the image before the H1 on phone; the H1 lands ~620px down.
- Luxury: 9 of 14 images were AI renders with invented brands; 82 real case studies were unused.
- The default site OG image showed an NBA logo and "austin@nba.com" (22 of 37 product pages).
- Custom hot foil configurator: emboss allowed on silk; edge foil + rounded corners blocked; edge-foil colour lost at cart; "Black 32pt" priced as 16pt; Mini 3×1.

## Images
64 house-style renders (Higgsfield Nano Banana Pro, refs: the real pinwheel logo + TUSK case study), each checked by eye and regenerated where needed. ~2 credits each. Full URL table: `claude/bc-revamp/img-manifest.md`.

## Open questions for Austin (jobs use the safe default until answered)
1. Custom hot foil black stock: 16pt or 32pt? (Labelled just "Black" for now.)
2. Red foil: add it to the custom hot foil ladder? (Dropped from the page for now; red renders exist.)
3. /business-cards/foil/100-gold-foil-black sells 100 cards but the hot foil minimum is 250. (BC-5 switches it to the 250/500/1,000 ladder.)
4. /business-cards/metal/etched-copper sells raw copper; the rule says PVD tones on stainless. Keep, redirect or remove? (Stays with "Get a price", no Product markup.)
5. Wood-eco "sustainably managed forests" claim, and its ReviewJsonLd: are they backed by anything?
6. Real case studies show painted edges on dark stock (Herbst), but the rule says dark edges are foil only. Which wins?
7. Sample pack $10 credit wording.

## Also flagged
On preview, the homepage hero (R01) sits on a light page background. Offer: darken it to match.

## Check-in 2 Oct, 08:00 Berlin: all six jobs finished on preview (nothing published)

| Job | Commit | Credits | Result |
|---|---|---|---|
| BC-1 | d69649d | 19 | Parts A + B done. Plinth tokens, dark-mode fix, coral contrast, HubHero/HubTile, product kit restyle. Homepage byte-identical. Paper × foil swap intact. |
| BC-2 | 789a5f5 | 18.2 | Hub rebuilt, 10 new images, classic rail + 9 classic product heroes. Still too tall: 14,400 desktop / 20,550 phone (fixed in BC-7). |
| BC-3 | d438f14 | 31.8 | 12 hubs on the template, CTA in the first phone screen (embossed 616px, fixed in BC-7). Painted edges + die-cut not converted (BC-7). |
| BC-4 | bc90b61 | 14 | Luxury: 15 real case studies + 5 house shots, NFC unblurred, raised UV on soft touch, captions gone, new OG. lux-08/09 repointed site-wide. |
| BC-5 | 85d8f6d | 24.7 | Part A only: foil/black/spot UV product heads fixed ($599 gone), NBA OG replaced, 53 stale head snapshots deleted. Part B queued. |
| BC-6 | ed22120 | 20.2 | Custom hot foil flagship done: data-driven, rules fixed, edge-foil colour reaches cart, new swap set for all 5 papers, red dropped, 237 KB first paint. Swap ~410 ms on dev (recheck live). |

Follow-ups sent (BUILD, no publish):
- BC-5 Part B `umsg_01m3xk5kd5f889r8afbnbx8eah`: remaining product families, redirects, OG crops, llms.txt, sitemap, audit. Also: no red anywhere for custom hot foil; trust row says "continental US"; raised foil colours limited to what its ladder prices.
- BC-7 `umsg_01m3xk64tzfv2sa08s8tv33bq0`:
  - convert painted edges + die-cut;
  - trim the hub (3-col 4:3 tiles, card list in a disclosure, 6 work tiles, tighter spacing; target ≤11k/16k px);
  - embossed fold fix; luxury band count;
  - regression and QA sweep (repointed crops, orphans, contrast, case-study photos ≤150 KB).

## Check-in 2 Oct, 12:00 Berlin: BC-5 Part B and BC-7 done (preview, unpublished)

- **BC-5 Part B** (771733d, 34.6 credits):
  - Every product page in scope passes the `--bc` audit: one head, live-ladder prices, FAQ markup that matches the page, and "Business Cards" as the second breadcrumb.
  - The 8 classic pages now have their own share crops.
  - Letterpress 200 shows "Get a price" (no live ladder).
  - Two legacy redirects were added and llms.txt rewritten.
  - Custom hot foil: six foils, no red. Trust heading: "Free shipping in the continental US".
- **BC-7** (80b06fc, 12.5 credits):
  - Painted edges and die-cut are on the hub template. CTA bottom at 390px: 576/586px; embossed now 563px.
  - Hub height 14,400 → 12,146 px desktop, 20,550 → 18,505 px phone.
  - Regression sweep OK. Orphans fixed in the shared hero.
  - Four light-on-coral buttons now use dark text (6.2:1).
  - Two broken case-study photos on custom hot foil fixed.
- **Sent: BC-8** `umsg_01m3y1210sfbkajhwj8ekztz98`:
  - hub title/description lengths;
  - "about 4 business days" on the thick and plastic FAQs;
  - "free US shipping" on metal;
  - redirecting painted-edge links and the dead embossed-wedding link;
  - last hub trim (how-it-works row, merge "Still deciding?");
  - the Challenger Brokers case-study photo record.

**Needs Austin:** every public foil URL contains the supplier's name (/foil/chenhui/...). That breaks the no-vendor rule, and it's why llms.txt can't list foils. Suggested fix: supplier-free foil slugs with 301s. Not done yet: it changes URLs in the materials library.

**Ready for Austin to review on preview and publish** once BC-8 lands. Nothing from this revamp is live yet.
