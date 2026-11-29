# Growth sprint: rolling status (SEO, landing pages, video, holiday)

Started 2026-10-01. Owner: Cowork SEO/growth chat. Last update: **13:50 UTC, 1 Oct**.

**Austin's brief:**
- fix the broken links;
- landing pages for the broad luxury phrases;
- metal to #1, and push plastic and NFC;
- wedding suites live now;
- packaging inserts, rigid and magnetic boxes, foil stickers and cards;
- holiday cards (Quick Ship + Studio) with an email warm-up;
- a video plan;
- adjacent products.

## Done
- **Cloudflare:** 1,461 legacy URLs → 301 at the edge (`pp_legacy_redirects`, sample 200/200 verified). Map: `legacy-redirects-live-2026-10-01.csv`. Restore candidates: `legacy-restore-candidates-2026-10-01.csv`.
- **Root cause of the traffic drop found.** 596 pages ship a generic title with no canonical in raw HTML; SEO job 01 fixes it (running in Lovable since 12:21).
- **Research:** 13 briefs:
  - RockDesign teardown (IA + pages)
  - metal, plastic/NFC and luxury SERPs
  - site audit
  - wedding suites
  - packaging
  - holiday trade + market
  - video/YouTube
  - adjacent products
  - completeness critic
  - metal/NFC-metal fact check (V1CE, RockDesign, CLF, My Metal Business Card and 7 others)
[line removed: personal]
- **Copy wave 1 written and QA'd:** metal hub, luxury pillar, cotton, thick, best-printers guide, plastic hub, NFC hub, wood.
- **Sent to Lovable** (queued behind SEO 01 and Studio 09; build only, no publish):
  - **02 metal hub**: includes Austin's facts (PVD on steel, copper/brass are coatings, 0.5/0.8 mm), removes "anodised" and the four conflicting price tables, and removes the unverified ★5.0 / 50k+ / named testimonials on nfc-metal;
  - **03 luxury pillar** (`/luxury-business-cards`);
  - **04 NFC hub**, plus truth fixes on `/nfc/nfc-metal`: "reads from the back", phone wording, chip lifetime, the conflicting "The math" block.
  - Specs are hosted on CDN; links are in the send log.
- **Held** until 02–04 clear the queue: 05 plastic, 06 thick, 07 cotton, 08 wood, 09 best-printers guide. Specs are ready and hosted.
- **Video plan:** `claude/seo/03-video-engine-plan.md`.
- **No cannibalisation (Austin, 14:15):**
  - every head term has one owner page: `claude/seo/04-cannibalisation-merge-map.md`;
  - the held jobs 05–09 carry addenda;
  - job 10 (consolidation pass + automated check) runs after the page jobs;
  - wave 2 is checked against the registry before packaging;
  - **no separate stainless spoke** (the hub owns it).

## Austin's answers (applied)
- Wedding: raise single-piece prices so pieces never undercut the suite.
- Metal: PVD on steel; copper and brass are coatings; 0.8 mm offered; very small runs (1–10) matter.
- `/letterhead`: unhide it (the app-side redirect to `/` goes into a Lovable job).
- Chenhui naming/links are fine. Hank is fine on the homepage as "the pressman".
[line removed: personal]

## In progress
- **Copy wave 2:** wedding suites + hub + guides, packaging (inserts, rigid, magnetic, foil stickers), `/business-holiday-cards`, `/holiday-cards`, gift tags, google-review-cards fix.
- SEO 01 review (raw-HTML proof; which app redirects were kept or removed, to mirror in Cloudflare).

## Decisions made by this chat (Austin said "you decide")
**Holiday cards**
- **Two pages:**
  - `/business-holiday-cards` (corporate money page: logos, bulk, team orders);
  - `/holiday-cards` (craft hub: foil, deboss, painted edge, luxury).
  - The two SERPs share 1 domain in 10, so they are different intents.
- **Quick Ship, 3 curated sets**, all 5×7 with A7 envelopes:
  - **Gilded Edge**: 32pt flat with a painted edge (gold or red);
  - **Black Core**: 32pt black-core flat;
  - **Raised Foil Fold**: folded soft-touch card, raised gold/silver foil.
  - Target $2.40–$3.40 a card at 100.
- **Studio, 3 curated sets**, custom design included, about 3 weeks after proof approval (an estimate):
  - **Pressed**: cotton, foil + blind deboss;
  - **Black & Metal**: black stock, metallic foil, painted edge;
  - **Duplex**: two-ply cotton with a two-tone edge and foil. Not letterpress, since Austin said no to letterpress as a line.
  - Target $4.50–$7.50 a card at 100. Nobody sells custom luxury holiday cards to companies; that's the gap.
- **Buy vs quote:**
  - Studio launches quote-only: "Get a price" goes to Studio/Gus with the set preloaded.
  - Quick Ship sets become buyable once real costs are in. Until then they show "Get a price".
  - Never an invented number.
- **New Year cards** are the honest fallback for Studio orders that miss Christmas.
- **Timing (estimates, never guarantees):**
  - pages live by about **Oct 9** to catch the October planners (searches: 1,600 Sep, 2,900 Oct, 6,600 Nov);
  - Studio proofs approved by about Oct 30, Nov 6 at the latest;
  - Quick Ship into early December.
- **Emails:** drafted into `email_campaigns` only after the pages are live and Austin has checked them on the front end.
  - Proposed: email 1 **Tue Oct 13** ("holiday planning is open", both paths);
  - email 2 **Tue Oct 27** (Studio proof window closing, New Year option);
  - email 3 **Tue Nov 17** (Quick Ship).
  - The existing Oct 6 send stays as is.

**Adjacent products: order of work**
1. Fix `/collections/google-review-cards` and migrate it. NFC Google review cards hit 40,500 searches in Aug (+2,000% YoY) against a weak SERP.
2. `/gift-tags` (seasonal; before mid-November).
3. `/membership-cards` (metal/plastic/NFC, numbered).
4. `/coasters`.
5. `/notepads`.
6. `/bookmarks`.
7. `/gift-cards`.
8. A wax-seal spoke.
9. Hospitality menus.
10. Certificates.

Matchbooks wait for a vendor. Not now: playing cards, punch cards, hotel keys, acrylic signs, luggage tags.

## Decisions waiting on Austin
1. **1–10 card NFC metal ladder** (we start at 25 today; My Metal Business Card charges $165 for 1 and $429 for 10, V1CE $149 a card). Draft: 1 = $95, 2 = $150, 3 = $195, 5 = $265, 10 = $345. Needs Hank's unit and setup cost first. Is chip tap-testing free on every small run?
2. **Holiday costs:** about an hour in the trade account (or API) for real 5×7 Quick Ship costs, plus a 5×7 Studio cost from Hank. Without them both tiers stay quote-only.
3. **Video:**
   - asset day (about 60 clips + intros);
   - cloned voice + disclosure;
   - Composio vs Buffer;
   - spend caps;
   - orphan channels;
   - wax seals?
   - (Full list in `03-video-engine-plan.md`.)
[line removed: personal]
5. **Copper/316 spec pages:** "Etched copper: 24-gauge raw copper" and "316 stainless" read as solid copper and 316 steel. Rewrite or 301 them (job 02 301s them once the spokes ship).

## At publish time (this chat does it)
- Cloudflare: remove or retarget the list entries that shadow new pages:
  - `/luxury-business-cards`, `/collections/luxury-business-cards(/)`, `/collections/premium-business-cards`, `/pages/faqs-luxury|premium-business-cards` → pillar;
  - `/cotton-business-cards` → `/business-cards/cotton`;
  - `/clear-business-cards-plastic/` → `/business-cards/plastic/clear`;
  - `/understanding-hang-tag-and-its-usage/` → the hang-tags guide.
- Re-verify the raw HTML of every new page after publish.

## Update 15:40 UTC
- **SEO job 01 done on preview** (commit `fce963c`): generic titles 598 → 0, missing canonicals 607 → 0. **Waiting for Austin to publish.**
- **Search Console connected** (`austin-gmail-gsc`): see `06-gsc-findings-2026-10-01.md`. Cloudflare work since:
  - 15 dead GTranslate language subdomains now 301 to English pages (2,500 exact URLs + catch-alls);
  - embossed legacy URLs and 16 two-hop items fixed.
- **Research swarm 2:** the plan is `07-growth-architecture-action-plan.md`. Highlights:
  - **Who buys** (24 months, about $742k, 922 customers): money comes from organisations ordering for several people. Hotels/resorts average $4.5k a customer, B2B teams $2.1k, finance $1.75k, law $1.25k; solo buyers $379. Coffee shops are under 1% of revenue (0/8 quotes converted).
  - 27% of customers reorder and bring 62% of revenue. **92% of first orders are cards, and almost no one adds a second product, so kits are the biggest untapped lever.**
  - Weddings convert at 3% from quotes; keep them for SEO and brand, with no paid spend.
  - Packaging: biggest open gaps are ribbon (weak SERP), shopping bags (one retail account reordered 4×), coffee bags (roasters, not cafés), tissue and wrapping paper. Nothing ships before landed costs.
  - Duplicate audit: Cloudflare is healthy. The real duplicates are library pages (Pantone U vs C, template paper colours) and the client-rendered inspiration pages.
- **Austin's decisions (15:20):**
  - the founder's wedding case study is public and fine;
  - inspiration stays ALL indexable, optimised at scale;
  - the old content generator goes off (job CC-OFF sent) and gets replaced by Content Engine v1;
  - /printing-for stubs are noindexed until their kits ship; kits get products, real case studies and labelled concept studies;
  - the site goes gentler and more feminine for the wedding and Pinterest crowd ("Atelier Light").
- **Sent to Lovable:**
  - wedding W1–W5 (suites, hub, 5 guides, all Atelier Light + 12 new light images);
  - holiday H1–H2;
  - CC-OFF.
- **Running:**
  - re-optimisation swarm (about 24 existing pages);
  - swarm 3 (Wayback brand history + Atelier Light spec; Inspiration engine v2; Content Engine v1).
- **Held:**
  - 07 cotton, 08 wood, 09 guide, 10 consolidation (last);
  - packaging pages, hang tags, gift tags and review cards, held until their images are generated.
