# Kickoff · Quick Ship vs Studio vs Custom: positioning, nav and regional catalogs

**Opened:** Fri 23 Oct 2026, from the 4over API chat (Cowork). Austin asked for this as its own chat so the API lane stays clean.
**Paste this file into a new chat as the first message.**

## The problem in Austin's words (condensed)
- Peppermint is known for custom, unique, risk-taking work. That's the brand and the reason people come.
- We're about to add a large Quick Ship line: 4over in North America, Print.com in the EU. It's four-colour process (offset or digital), so it's limited and, for design nerds, boring. Still, we want the traffic and the sales, and it can look great with the right design.
- **Every visitor, wherever they land, should quickly understand both paths:** we have Quick Ship products, AND we're really a custom studio. The main nav matters most because everyone sees it.
- **The March relaunch had three tiers:**
  1. **Quick Ship**
  2. **Studio products:** curated semi-custom recipes with live instant pricing, e.g. double-thick black uncoated + gold foil + matte. Classic combinations that carry across every product type: cards, envelopes, invites, pocket folds, packaging.
  3. **Fully custom:** quote request, consultation, go.
- **The honest observation (15 years):** even with self-serve products on the page, many customers still send files, fill out a quote request and want a human conversation. Maybe they're overwhelmed by options, inexperienced with materials, or missing the old press-check experience (talk to the pressman, see a proof, Pantones in the light box). Once they feel the plan will make their design sing, they pay happily.
- **The tension:** extreme customisation fights scalability (new paper, Pantone or foil hunts every time).
- **The customer base:** mostly small and medium customers who spend more to look big. Big brands often buy simple and cheap.
- **Goal:** more orders, more profit, and a business that runs without Austin (a clean exit, the kids, or Bailey as manager). He wants pushback, not a yes-man.
- **Regional:** show EU visitors Print.com Quick Ship and North American visitors (US, CA, MX) 4over Quick Ship. Show everyone the same custom and Studio work, sourced from China, Korea and elsewhere.
- **The new Products menu** (NAV-PRODUCTS-2) looked cool in preview but may need love: hierarchy, what to downplay, and a proper look at mobile and tablet, especially as it grows.

## Facts already settled (don't re-decide)
- **One URL per product, Standard → Custom in one configurator** (`claude/agent-ops/override-2026-10-22-one-page-two-paths.md`). The hero and gallery lead with custom work; the buy box opens on Standard; a "Go further" group shows the custom options; there's a live flip with "Back to Quick Ship". That file was a starting design; it changes through A/B tests, not opinion.
- **Catalog scope and waves:** `claude/agent-ops/override-2026-10-22-standard-catalog-scope.md`.
- **Shipping display:** ground baked in, air at checkout, the calm "shipping ≠ production" line, no urgency copy (`override-2026-10-22-shipping-display-and-production-speed.md`).
- **Pricing:** Quick Ship = 2.5× landed (`price_rules.quick_ship`). Custom pricing is Austin's gate, and the `custom_instant_checkout` flag is off.
- **Print.com coverage (our account, 17 Oct):** EU-27 + CH, GB, MC, no US. 4over covers the US (Canada is international only, ~$45 shipping). So North America = 4over and Europe = Print.com.
- **What's built (as of 23 Oct, not yet published):**
  - NAV-PRODUCTS-2 (`7cc3517f`): 5 families (Business Cards / Cards & Stationery / Marketing & Signs / Wedding & Events / Packaging & Labels), Quick Ship chips, `/quick-ship` hub
  - MAJESTIC-PAGES-1 (`735f94e42`): dual raised, pearl, natural, `/greeting-cards` (staged, quote only), `/announcement-cards`, `/invitations/standard`, the shared `ProductConfigurator`
  - MAJESTIC-PAGES-1b: greeting cards staged
- **March leftovers in code:** `TierBadge` (QUICK SHIP / STUDIO), and Studio trust badges ("3 week turnaround"). Check what survives in the live site before designing.

## Related lanes (coordinate, don't duplicate)
- **4over / Quick Ship data and pages:** the 4over API chat, `claude/vendor-api/00-status.md`.
- **Print.com:** `claude/vendor-api/printcom/00-status.md`.
- **Geo, language and currency:** the i18n / XLATE chat (`claude/i18n/`). The regional catalog switch must use its locale/region signal, not a second one.
- **Studio V3 / chat-first estimator:** `claude/one-brain-many-doors-convergence-plan-2026-09-30.md`. That's where "capture the press-check experience" probably lives.
- **SEO cannibalisation registry**, before any URL change.

## Questions this chat answers
1. **Brand signal from any entry point:** what tells a visitor from a Google Shopping ad for a $150 raised-foil card that we're a custom studio, without slowing the buy? And the reverse for a visitor landing on a letterpress case study?
2. **Two tiers or three?** Do "Studio" recipes earn a name and a place, or live inside the product page as "signature builds" between Quick Ship and fully custom? Naming, badges, turnaround copy.
3. **Studio recipe library:** the classic cross-product recipes (black + gold, cotton + letterpress, kraft + white ink…), with instant pricing from the Studio engine. Which 6–10 first, and which products each spans.
4. **Nav:** hierarchy, what to downplay, Quick Ship's weight, plus a desktop, tablet (768–1024) and phone review of NAV-PRODUCTS-2 with screenshots, and how it scales to 3× the items.
5. **Regional Quick Ship:**
   - one page, with the SKU source switched by region
   - IP sets the default, the ship-to country decides at the cart
   - the "not available in your region → Studio/Custom" state
   - SEO (same URL, no cloaking: crawlers see a neutral version)
   - the feed per country
6. **The consultation instinct:** design for it rather than against it. Make "talk to a human" a first-class, fast, scalable path (chat, a booked 15-min call, a sample pack) instead of a failure of self-serve.
7. **Measurement:** what we A/B first, and the metrics (revenue per visitor, AOV, quote→order rate, Quick Ship checkout rate, custom share of revenue).

## Starting view from the API chat (to challenge, not adopt)
- **Austin's intuition matches the economics.** Custom and consultative orders are the high-AOV core. Quick Ship's real jobs are acquisition (Shopping, SEO), low-friction first orders and repeat business, not the brand. So Quick Ship gets a clear lane but not equal billing.
- **Customers shouldn't pick a tier up front.** Organise by product (what they came for). The tier ladder (Quick Ship → Signature/Studio → Custom) appears on each product page and hub. Three nav pillars named after tiers make people decide something they don't understand yet.
- **Studio recipes are the differentiator** nobody else does well: fancy and instant. They're worth building, but as named "signature builds" on product pages, with the same reassurance line and a "talk it through first" button next to Pay.
- **Push back:** "people still want a quote" isn't a bug to engineer away. Make that path faster (same-day price and proof) and measure it. And be careful putting 2.5×-priced plain products in front of customers: keep Quick Ship to the premium-ish standard line, or it reads as an expensive Vistaprint.

## Constraints
- **Firewall:** no vendor names, costs, locations or sources customer-facing.
- **Dev sends** only 06:00–12:00 UTC, logged in the day's send log; publishing is Austin's.
- **Pricing rules** are Austin's.
- **AI cost discipline** before any scheduled or background AI.
- **Rules** go into `claude/agent-ops/` the same session.

## Deliverables
1. A one-page positioning decision for Austin: tiers, names, nav hierarchy, the brand signal, with a pick plus a default if he's silent.
2. A nav review with screenshots at 1440 / 1024 / 768 / 390, light + dark.
3. A Lovable prompt for the nav/hub changes (NAV-PRODUCTS-3).
4. The Studio recipe shortlist.
5. The regional catalog design plus a prompt, coordinated with the i18n chat.
6. An A/B plan.
7. A status file at `claude/positioning/00-status.md`.
