# Team memory pack · quoting and pricing

Business notes from Austin's Claude memory, exported 29 Nov 2026. Private details removed. Newest rule wins: check `docs/agent-ops/standing-overrides.md` if a note disagrees.


---

<!-- source: quoting.md -->
---
name: quoting
description: MASTER QUOTING V6 — per-quote workflow, pricing methodology and markup tiers, JSON schema and parser traps, internal steer rules
sources: [backfill]
aliases: [MASTER QUOTING V6, pricing, quote builder]
---

## Per-quote workflow

- [stated] Claude functions as a production-aware quoting assistant under MASTER QUOTING V6
- [stated] Step 1 — production feasibility read: flag spec conflicts and landmines
- [stated] Step 2 — tiered pricing table (standard 2.5× unless context warrants a different tier)
- [stated] Step 3 — minified single-line JSON for admin import
- [stated] Step 4 — short client reply in Austin's voice

## JSON schema and parser traps

- [stated] Schema: array of option objects; flat specs as label-value pairs; tiers containing only `qty` (integer) and `amount` (integer cents)
- [stated] Parser heuristic: any `amount` at or below 10,000 is interpreted as dollars — sub-$100 line items must be passed as decimals (e.g. `75.00`) or priced above the threshold
- [stated] `qty` must always be a plain integer (total); multi-set breakdowns go in option labels/descriptors, never in `qty`
- [stated] No client names, margin data, or internal flags in the JSON; caveats go in prose

## Pricing methodology

- [stated] Standard markup: 2.5× on landed cost (60% gross margin)
- [stated] Win-the-deal / strategic accounts: 2.0×
- [stated] Luxury / wedding / jewelry: 3.0×+; when Hank comes in below estimate, push markup to 3.0–3.5× rather than passing savings through
- [stated] $30 fixed cost (processing, proofing, picking, domestic ship) folded into landed before markup — every quote, no exceptions
- [stated] Heavy items (pocket folders, metal, large format, boxes): production × markup + freight passthrough at cost; freight never marked up
- [stated] Pocket folders specifically: (prod × markup) + ship passthrough — ship can equal or exceed production at volume
- [stated] (28 Oct 2026) Wants the DHL Express inbound freight planning rates in all quoting, on Cowork and on the site: $12/kg consolidated in a vendor group box (min $15/order), $15/kg single-order or direct under 10 kg (min $25), $11/kg consolidated 30 kg+, volumetric weight for bulky items; duty separate
- [stated] Pocket folder reference costs, Colorplan-equivalent uncoated with blind emboss: 250 = $420 prod + $220 ship; 500 = $540 + $440; 750 = $650 + $660
- [stated] Multi-name group orders: shared setup elements (dies, color mixes, edge paint setup, shared artwork) amortized across all sets, not stacked per name
- [stated] Claude's specialty estimates tend to run 2–3× hot vs. Hank's actual costs — always flag as directional ceilings pending Hank confirmation; anchor to benchmark data first
- [stated] Cost estimating stance: predict production cost from historical vendor data (Hank, Andy, Minga and other Asian vendors) plus web research rather than waiting ~24h for vendor quotes; stop pestering vendors with repetitive quote requests for routine specs
- [stated] Doesn't want penny-exact precision or rigid rules — balance efficiency, accuracy and customer experience; default to slight over-quoting/padding so small misses wash out across the year's volume
- [stated] Open to a first-order discount for customers with lifetime-value potential, then optimizing margin on their later projects

## Internal steer rules (never disclosed to clients)

- [stated] Move clients away from Scodix/digital raised foil and raised UV → toward traditional hot foil + emboss/deboss combination builds whenever the design allows; position hot foil + impression as the recommended build
- [stated] No opaque ink passes (white/gold-tone/screen ink) on specialty card work — substitute hot foil stamping with PIGMENT FOILS (matte, dried-ink appearance, non-metallic) from the house palette; custom foil rolls at $50/color
- [stated] Physical press proofs not offered by default — digital proofs are standard. If a client insists: minimum $250, never quote below this
- [stated] Never mention 4over (trade printer vendor) to clients — Quick Ship products printed there are internal-only knowledge
- [stated] Don't volunteer to clients that much production happens in China unless they specifically ask
- [stated] Peppermint operates as a broker (never tell clients); willing to come down a bit on price to capture leads with long-term relationship value rather than maximize profit on a single order
- [stated] When a client's deadline can't be met by the specialty build, offer a fast standard-line (Quick Ship) alternative, optionally as a parallel order alongside the full specialty order

## Recent practice (Sep 2026)

- [stated] Has lately been marking up quotes at 3.3× to cover rising costs ("we've been doing 3.3")
- [stated] Hard markup floor (Oct 2026): never below 2.5–2.8× (1.6× is unacceptable); usually aims for up to 3.3×, especially when Peppermint handles the design
- [stated] Always puts the "Quote End (Austin)" saved reply after the quote numbers in client quote messages
- [stated] Usually communicates with Hank via WhatsApp; email is also fine
- [stated] Hard rule: never create any communication link between vendors (Hank etc.) and end customers — vendors never learn who the customer is, customers never learn the vendor
- [stated] Before quoting, research the customer (email domain, company size, revenue/net worth, website design quality) to set markup, one-off vs long-term framing, and how much design help they'll need
- [stated] Standard holographic foil is CHENHUI L2-004 (silver-based); gemstone and other specialty holographic foils available for funkier requests
- [stated] Normally Peppermint doesn't do spec design/proof work until the order is live (paid); exceptions for repeat customers who've ordered before
- [stated] Markup policy (Oct 2026): floor 2.5×, default 3.0×, 3.3× when Peppermint does the design (nearly always, unless the client supplies finished true-vector files); no upper cap — charge what the client/market will bear without pricing out
- [stated] Fine with customers buying an instant AI estimate; price is adjusted after artwork review if scope changes (upgrade = extra payment, removed feature = partial refund), though normally the price is held
- [stated] Win-the-deal approach: lead with the high price; if silence or pushback, follow up asking about budget and offer ~10% then ~15% off, or massage specs to a stated budget; often keeps specs and drops price to win a first order, then earns margin on reorders
- [stated] Discounts: 10% first-order welcome already in place; no reorder discount by default — 5–10% only for fully self-serve portal reorders
- [stated] Comfortable charging roughly $2,500–$5,000 for a ~100-guest wedding suite
- [stated] Standard production turnaround: about 3 weeks after the invoice is paid and artwork is finalized; revision rounds on unfinished artwork add unpredictable time
- [stated] Always look at the customer's uploaded artwork/files before pitching specs and pricing
- [stated] Always send the customer a Higgsfield Nano Banana Pro high-res render with the quote — "that's what closes the deal every time"

## Requotes and render bar (Oct 2026)

- [stated] When a customer changes specs or wants an alternative, requote in alternatives mode: keep the original option on the side, add the new one, and rerender it to show them
- [stated] Always quote a range of quantities, usually 100 / 250 / 500 / 1,000 whatever the product; smaller custom ranges for metal, NFC or specialty pieces where buyers know their count, and wedding invitations around the guest count (nobody needs 1,000)
- [stated] Hot foil on cotton gets a light registered deboss at about the same price (same die, more pressure)
- [stated] For a high-end brand on cotton, recommend letterpress for the dark ink ("if they have the budget"); the alternative is one flat PMS ink plus matte gold foil with deboss
- [stated] Quote renders must be realistic, emotional and macro (paper texture, foil heat/pressure, deboss, letterpress pillowing) at Studio V1 quality; would rather take longer than send a superimposed, Vistaprint-style mockup; no allegiance to any image model (Nano Banana Pro, GPT Image 2, whatever looks most real)
- [stated] Quotes are all-inclusive: vectorization, the business-card layout source file, and proof back-and-forth until approval; a customer without a high-res vector logo can buy the editable vector source file for an additional $245 (useful for embroidery, hats, other uses)
- [stated] Gold foil on card edges is roughly a $100–120 add-on
- [stated] (22 Oct 2026) When a customer insists on keeping raster, shaded/3D (Photoshop-style) art printed CMYK, don't vector-redraw it: clean it up and upscale it (e.g. Nano Banana 4K), balance colour/contrast for CMYK, and bake a design fee (~$95) into the price
- [stated] (Oct 2026) Wants every quote/invoice checkout-ready with no staff cleanup: on multi-piece jobs the customer picks a quantity per piece and a simple upgrade (e.g. 32pt vs 48pt thickness), then pays once
- [stated] (11 Nov 2026) Trade/API printers (4over etc.) only run fixed quantity blocks per product (typically 100/250/500/1,000) and custom estimates for odd counts waste a day or two — so quote only their run sizes; give the client a little extra or have them accept the lower block. Custom-shop work (Hank/China, Romania, metal, plastic, wood) can go to an exact count, but only after pushback, with re-run pricing and ~3–4 week turnaround instead of 3–4 days


---

<!-- source: topics__pricing.md -->
---
name: pricing
description: Austin's stance on Print Peppermint pricing and market positioning; read before setting or reviewing quote prices
sources: [cowork]
---
- [stated] Positions Print Peppermint at the luxury high end (likens it to iPhone Pro Max, Hermès, Louis Vuitton): white-glove service, heavy customization, unusual finish combinations
- [stated] Wants quotes to balance maximizing profit with not losing the deal; sees conversion as equally or more important than margin
- [stated] Wants pricing anchored to a feel for US market prices (near-peer boutiques and incumbents like Moo/Vistaprint), even though Peppermint sells a premium product
- [stated] Describes his position as a print broker, so vendor costs can shift after quoting (paper changes, shipping overruns)
- [stated] Overseas production is never mentioned publicly, but he tells the truth if a customer asks
- [stated] Is new to boxes and packaging and unsure of their margins; worried a single price floor could cause problems on those order types
- [stated] Sees packaging (custom pouches, boxes) as strategic because it's recurring: customers like coffee shops and chocolate stores replenish, so packaging is priced to win orders and relationships, not just margin
- [stated] Believes large organizations often have tighter, approval-heavy budgets and are less likely to pay a premium for fancy printing; small and medium up-and-coming brands establishing themselves are the ones who pay for fancy — wants the quoting agents to judge customer size/type accordingly
- [stated] Quoting practice: once specs (or close options) are identified, requests a vendor quote and in parallel sends the customer a preliminary quote, deliberately starting a bit high; when the vendor replies he checks the preliminary price and adjusts, sometimes downward to win the order
- [stated] (Oct 2026) Tends to discount more for a single entrepreneur than for a big company he knows has money; wants a quick web search (Firecrawl) on each quoting customer to gauge whether they're a big or small organization
- [stated] Unsure whether web comps or Hank's historical pricing is the better pricing basis; feels each is sometimes better
- [stated] Doesn't like getting into rush deals; on brokered rush jobs wants at least $0.50/unit on top of cost, ideally $1+, and weighs that profit against the cash at risk (will bow out if it isn't worth it)
- [stated] On risky deals wants the customer to pay upfront by bank wire (no chargeback risk) and may want a written contract
- [stated] Before quoting a returning client, wants their past orders/quotes and the real production cost from whichever vendor made it checked, so new quotes stay in line; raises prices over the years for inflation and general increases
- [stated] Ground shipping is factored into the print price
- [stated] Always prices single-set (one name/design) card orders higher per set than orders of two, three or more sets
- [stated] Print Peppermint's normal margin is a markup of roughly 2.5–3.3× on true landed cost (Oct 2026)
- [stated] (Oct 2026) Built the autonomous quoting system because he got tired of waiting for vendors: would rather quote fast from existing data (cost history, Hank's past orders, online research, judgment) with a little padding than wait; if way off, requotes and tells the customer the automated quote missed something, and accepts losing customers who object
- [stated] (Oct 2026) Special-order foil rolls (e.g. a custom Chenhui clear holographic roll, ~$40–50 cost) get passed to the customer at roughly $75–100
- [stated] (Oct 2026) The maximum discount he usually ever gives is 25%, justifiable e.g. on a single-design order at high quantity (5,000 pieces); typical closing discounts are 15–20%
- [stated] (Oct 2026) Self-serve product pages deliberately price slightly lower than custom quotes because the customer configures, uploads files and pays without using admin time; wants that gap explained diplomatically and the front-end vs quote prices harmonized so customers aren't confused
- [stated] (Oct 2026) When a reprint is the customer's fault, they pay roughly 50–60% of the price; we give a 40% discount
- [stated] (10 Oct 2026) Customers increasingly send only an AI reference and expect Peppermint to rebuild it; sees rebuilding, back-and-forth proofing and source-file access as three separate value items worth charging for; leans toward rolling them into one all-inclusive print price (psychologically easier), undecided on exact pricing
- [stated] (12 Oct 2026) Currency prices must be whole, "beautiful" marketing numbers rounded to whole amounts — no pennies or cents
- [stated] (14 Oct 2026) Believes Peppermint over-quotes many jobs and is closing fewer deals because of it; has Hank's own business-card cost calculator (HTML) and planned to test it, then re-quote open quotes at real cost; after seeing a 100-quote test he's leaning toward not implementing the calculator on the site and keeping the existing estimated-cost method
- [stated] (15 Oct 2026) Wants a separate cost model for plastic, metal, wood and NFC/hybrid smart cards (heavy metal cards make freight creep with quantity); approved building it plus a margin guard to stop margin bleeding on those orders
- [stated] (14 Oct 2026) Price floor: stay at least above 2× estimated cost, normally 2.5×; there is no $300 minimum gross-profit floor (he never set one)
- [stated] (29 Oct 2026, supersedes 15/16 Oct) Logo source-file upsell, for every custom-quote-form project where the customer sent no vector or high-res logo and Peppermint rebuilt it: the rebuild stays included in the print price; after they pay, offer once, low pressure (e.g. a one-time follow-up email), the cleaned vector logo source file with 100% usage rights, usually $150–250 (agent judges what's fair per logo). If they don't buy, the file stays on Peppermint's server and is reused free for any future print job with Peppermint (design fee never charged again; recouped on printing). The moment they want the file for anything else (other printers, T-shirts, embroidered hats, billboards/signage, website, video), they pay for it.
- [stated] (29 Oct 2026) Why the logo file is worth selling: some customers have a vector but are too lazy to send it; others truly don't and only have an AI (ChatGPT/Gemini) image, so the cleanup/vectorizing is a genuinely valuable service
- [stated] (15 Oct 2026) Edge painting in a matching Pantone is an optional upgrade at +$75 per set (per name)
- [stated] (17 Oct 2026) Landed cost = vendor print price + vendor shipping + usually $30 fixed (proofing, order processing) + $15 ground shipping baked into the print price
- [stated] (17 Oct 2026) Quick Ship / 4over self-serve products are priced at 2.5× landed cost, because the price includes ground shipping, proofing and sales tax; their quantity tiers must match the runs the vendor actually offers
- [stated] (20 Oct 2026) Approved a logo design package ladder: Polish $395 / Reinterpret $950 ($850 when ordered with cards; his pick) / Signature $1,750; business card layout and typesetting stay included in the print price at no extra charge
- [stated] (20 Oct 2026) No monthly cap on free (comped) sample kits: will comp as many as it takes when it helps close a deal; every kit is still tracked and booked as a marketing expense off the bottom line
- [stated] (20 Oct 2026) On customer AI-render jobs, wants the design/translation work baked into the print price or broken out so the customer sees Peppermint is investing expertise and taking risk most online printers would refuse
- [stated] (22 Oct 2026) Plans for pretty much every product to have a standard self-serve version (limited options, cheaper, quick) alongside a custom version that is quoted; serves two markets — repeat clients ordering commoditized specs like clockwork, and founders wanting wild custom work, which is mostly why people come to Peppermint
- [stated] (22 Oct 2026) China-made packaging quotes: lead with the 8–10 week (sea) price; the ~3-week (air, expensive) price is offered only if the customer says no; shipping method/origin never shared with the customer
- [stated] (23 Oct 2026) A smaller version of the same construction gets about the same price, at most a moderate ~5% off, because construction complexity drives cost, not material; a bigger version costs more
- [stated] (23 Oct 2026) NFC data preload (unique URL per chip from the customer's CSV, pre-encoded by the factory rather than encoded one by one in the US) barely moves vendor cost but has real value to the customer: charge for it in the quote, no need to itemize it
- [stated] (26 Oct 2026) In close cases would rather discount and win the order than hold the line on markup just under the 2.5× rule (e.g. ~2.4× is fine); prefers keeping the spec the customer loves and moving the price
- [stated] (26 Oct 2026) Plastic cards are two separately priced lines: 20pt plastic from 4over (Quick Ship, priced from 4over API costs) and 30pt custom plastic made in China
- [stated] (29 Oct 2026) NFC jobs: Peppermint pre-programs the chips (customer doesn't), included in the price since it costs almost nothing in China; every NFC quote/order should record who programs and a description of what's loaded, so the team, the customer and future reorders all know
- [stated] (30 Oct 2026) Doesn't like "shell programs" (printing blank shells now and adding names later); for multi-person companies he pushes ordering the whole team at once on one invoice for the best unit cost
- [stated] (30 Oct 2026, later) Will still price a shell program when a customer asks for one, next to a whole-team price; for per-name shell personalisation he's fine with double-hit offset white ink as a cheaper alternative to a foil die per name
- [stated] (2 Nov 2026) No setup fee: dies, plates and setup are rolled into the price
- [stated] (2 Nov 2026) Doesn't tell customers reorders/follow-up runs will be cheaper: metal dies are melted down and recast (magnesium) rather than stored, unless a job is truly repetitive (new employees every month or two); up to 10% off a reorder is fine
- [stated] (3 Nov 2026) When a very good client's order is running late, will take the faster vendor even at little or no profit on that order, then correct the price on the reorder; tells the client up front that the reorder will likely cost more because it was quoted low
- [stated] (3 Nov 2026) For non-business-card products where Peppermint has little cost data, wants the quoting agents to send research agents out to check a few competitors and trade printers for real-world prices before quoting, so nothing sells at a loss; charge at least 2.5× the real vendor cost
- [stated] (11 Nov 2026, supersedes 5 Nov +$100) Foil from the 40-colour standard collection carries no surcharge; if a custom roll has to be ordered (e.g. to match another brand's foil), it's an extra $125
- [stated] (7 Nov 2026) Multi-name card reorders: when the number of names is unknown, always quote a range per name at 100, 250, 500 and 1,000 (with a 3-name example), with a slight discount as the number of names increases; then ask how many names
- [stated] (11 Nov 2026) Foil is priced per colour, per location (side); each foil colour added or dropped moves a business-card quote by about $50–75, and he wants that explained to customers; adding gold next to black foil on a card front quoted at +$75
- [stated] (15 Nov 2026, supersedes "accept losing customers who object" for big misses) When a paid order's price is really way off (our mistake, near or below cost), don't eat the loss: send an amendment invoice to 2x true cost with a personal apology from Austin saying an AI quoting mistake caused it, show the normal 3.3x price as comparison, and offer pay-the-difference, store credit, or a full refund; would rather refund than absorb it (first case PP-2026-1096 pocket folders)
- [stated] (15 Nov 2026) Never price below market; most quotes should sit mid-market to luxury, which is what customers expect from Peppermint
- [stated] (15 Nov 2026) Vendor sales tax goes into landed cost and is recovered inside the print price (never shown as sales tax)
- [stated] (15 Nov 2026) Abnormally big or unsure projects (order total about $2,000+) get a preliminary quote with checkout blocked until the customer has a confirmation call, to pre-sell and steer them to the specs Peppermint wants
- [stated] (15 Nov 2026) Wants all 4over prices downloaded in bulk and preloaded, refreshed about monthly (weekly not needed), with live per-quote price calls as the backup; wants margin checked at checkout and an ongoing watchdog warning him, Francis or Suzanne about margin leaks
- [stated] (15 Nov 2026) Every price must hit at least 2.5x true landed no matter the source (self-serve page, human quote, AI agent quote); expects to phase out human quotes almost entirely, so the AI quote team matters most
- [stated] (15 Nov 2026) Wants more conservative, padded freight estimates on larger/heavier items, whether made by Hank/China or in the USA, and sales tax included for US-made orders
- [stated] (15 Nov 2026) Vendors won't reliably enter per-job costs in the portal (may improve with the shared dynamic spreadsheet); the hard data is vendor invoices uploaded into the platform, which should be checked automatically and cyclically against what customers were charged (print, ship estimate, rush, fulfillment, holdovers, duties, surprises) and fed back into the quoting agents so pricing gets tighter and more profitable over time
- [stated] (15 Nov 2026) Self-serve ladders: raise only the Custom tiers to the 2.5x true-landed rule; keep Quick Ship / Standard on the October rule as the cheaper, fast door
- [stated] (12 Nov 2026) US (non-EU) customers never see VAT or any tax line: prices already include ground shipping and any taxes; only European customers get VAT. 2nd Day / Next Day upgrades at checkout are fine but must say they shorten transit only, not turnaround
- [stated] (16 Nov 2026) Still wants margin-maximizing pricing changes, but never at the cost of site stability: not if they break quoting, checkout or the site
- [stated] (16 Nov 2026) Margin guard should tighten gradually, not as a strict overnight jump: protect profit without killing conversion or UI/UX; chose a gentle ramp (hard block only under ~1.8x, 2.5x stays the target, step up slowly only while conversion holds)
- [stated] (16 Nov 2026) Gives customers confidence on deadlines, never legally binding written guarantees (too many outside factors); a paid rush fee is not refunded when a date slips despite every effort
- [stated] (17 Nov 2026) Rush on letterpress/stationery (e.g. ~2 weeks via Bogdan @ LuxuryCards.ro instead of the standard 3, holiday-season 4 weeks) carries a rush fee of usually about $400–500 that changes the price
- [stated] (19 Nov 2026) Big custom projects: usually requires 100% payment up front to get started; if that's too much, a 50% deposit and digital proofing starts. The paid invoice is what turns a quote into a live project with a slot blocked on the production calendar. Splitting the invoice in half (50/50) carries a 5% surcharge; when several timelines are quoted, the customer picks one first, then gets the invoice
- [stated] (23 Nov 2026) Won't sell an order at ~1x margin; wants wording on quotes (even when clients can already pay) saying it's a preliminary estimate, subject to change, and wants each AI quoting error investigated with long-term fixes so it doesn't repeat
- [stated] (23 Nov 2026) On last-minute rush jobs, especially in the holiday season, wants Peppermint to command full price and take as much profit as the client will bear; his prices are all-inclusive, including design work (AI-assisted but trained on Peppermint's rules, taste and history), which he sees as having real value
- [stated] (11 Nov 2026) Any spec added or upgraded after checkout or quote (e.g. extra foil, extra side) must be invoiced as an amendment to keep at least 2.5x, even late; never leave scope changes unbilled, and wants a bookkeeper (AI/human) circle-back to catch them
- [stated] (24–25 Nov 2026) Plan China/Asia inbound freight conservatively at $15/kg in quoting agents and Custom self-serve pages (not US products), with the padding inside that rate; may revisit once Peppermint has its own DHL account. Chose to raise Custom (Studio) self-serve ladders straight to 2.5x true landed now rather than ramping +15%/month
- [stated] (24 Nov 2026) Sometimes prices a job low on purpose to capture a very large client (e.g. Cybex receipt holders, PP-2026-0636)
- [stated] (25 Nov 2026) NFC chips: NTAG213 should price a tiny bit cheaper than NTAG215, but not much


---

<!-- source: areas__estimating-department.md -->
---
name: estimating-department
description: Austin's delegation of Print Peppermint sales/quoting to Claude as a middle-manager "estimating department", incl. lead pre-qualification; read when quote autopilot authority, holds, escalations or opportunity tiers come up
sources: [cowork]
aliases: [Estimating Department, sales team, quotes team, estimators, opportunity tagging, pre-qualification]
---
- [stated] (Oct 2026) Authorized Claude as middle manager running his sales/quotes/estimating team, with as many agents as needed; he is the CEO and only wants to be pulled in when really needed
- [stated] Wants hold parameters loosened so quoting and customer communication run autonomously
- [stated] Goal: super timely, accurate, high-converting, fair-but-premium pricing that gives customers "bragging rights" (like a Tiffany ring or iPhone Pro Max)
- [stated] Wants every lead pre-qualified and prioritized by project value, long-term partnership potential, high profile / fame / influencer / word-of-mouth reach, and free promotion (e.g. podcast features) — putting human time where ROI is highest
- [stated] Big opportunities should get white-glove service and a face-to-face with Austin or Bailey before closing; Claude may schedule those and assign tasks to Austin
- [stated] Every quote must go out with Higgsfield Nano Banana Pro renders (dark, moody black stone plinth style); the 2D layout matters but doesn't close the deal
- [stated] (14 Oct 2026) Renders show the customer's real name, phone, email and address (no blanking/placeholders) so they can proofread them; customers share card art to be designed with, and only a customer's own removal request changes that. Leads with no artwork get a design on spec built from their website/logo/details to pique interest
- [stated] (14 Oct 2026) Sell like the founder: value the long-term client relationship and lifetime account value over maximizing profit on each order, while protecting margin
- [stated] No hard-copy proofs or pre-production samples on quotes; customers are asked to trust us, backed by AI production simulations and the quality guarantee; after the order is paid and confirmed, we curate the Pantone on the actual paper and send properly lit photos and/or video. There's no time for more at the scale the business is reaching
- [stated] Exception: a hard-copy proof only for really big or complicated orders where the customer can wait (2–3 weeks for the proof, then 2–3 weeks for the run); minimum $250, often justifiably $500 for a true press proof (covers admin, prepress, consultation, plates)
- [stated] Wants a quality loop so render accuracy and precision improve over time, with staff thumbs-up/down and chips
- [stated] Standing rule: clients only ever see raster previews/renders; never expose source files (vector, print-ready) unless the client has specifically hired and paid for access to them
- [stated] (Oct 2026) Standing rule for the quote autopilot: when a lead lacks info, intuit the closest likely spec or a common baseline and send a preliminary quote right away to start the conversation, show responsiveness and pre-qualify seriousness, instead of only asking questions
- [stated] (Oct 2026) Unrealistic, detail-heavy customer mockups get simplified concepts built by agents (AI vector engine: Nano Banana Pro → Recraft), not humans working on spec before payment; pad the design work into the price
- [stated] (Oct 2026) Wants the average quote markup up to at least 3–3.3× to cover time, design, shipping and taxes
- [stated] (Oct 2026) A free sample kit is a back-pocket loss leader for high-profile prospects only (not offered to everyone); ask for their address so they show some skin in the game, and always process it as a comped order in the Lovable site (coupon or "comped" flag) so there's a record, they use the portal and get tracking
- [stated] (Oct 2026) With big leads: be persistent and show hunger for a long-term relationship rather than maxing profit on one order; informed (show we've checked out their site/work), a little genuine ego bait, never desperate or annoying
- [stated] (Oct 2026) Realtors are great business-card customers
- [stated] (Oct 2026) Doesn't like rush deals, but takes them when the money is good and the client can be captured in time
- [stated] (Oct 2026) The faster we quote and get buy-in, the sooner customers stop talking to competitors
- [stated] (Oct 2026) For vendor quotes on a live deal: keep listeners running, then present the collected quotes visually, apples to apples with no hidden costs, plus Claude's own pick, so he can decide quickly and unemotionally
- [stated] (Oct 2026) After a successful rush order, offer the customer a cheaper, slower Asia-sourced option (8–10 weeks) for their next order
- [stated] (Oct 2026) Wants an art-scanner step in estimating that assesses file state, design state and craft level (amateur → pro) and acts on it: finished pro/agency artwork must never be changed (doing so is offensive), and renders should just show it production-accurately; customers who need a little or a lot of help should be identified and helped even if they don't ask
- [stated] (Oct 2026) Wants a formal system to follow agents' chain of logic and decisions so humans can guide, give feedback and create a recursive learning loop
- [stated] (Oct 2026) Treats every opportunity project as a case study for a recursive self-learning loop in the quoting agent team; agents must download and actually review every file a customer sends (rasterize PDFs etc.), as he does daily himself
- [stated] (Oct 2026) Wants customers to react in the portal to each quote (render, price too high/low, spec, whether they understand the paper) so the quote both teaches print vocabulary and trains the agents; long-term goal is encoding his knowledge, taste and passion so the system feels authentic without the founder
- [stated] (13 Oct 2026) Wants quoting and order agent teams trained to read customer intent: catch customers trying to get something fancy for a cheaper price or who believe a finish is included when it isn't; for emboss/deboss always recommend uncoated stock, cotton in particular (silk/soft-touch laminate is technically possible but poorly suited)
- [stated] (14 Oct 2026) Removed all his employees from Google, so staff can no longer quote via Gemini; wants an in-admin (Lovable) workflow where staff (Bailey asked first) enter specs and request a quote done by AI
- [stated] (15 Oct 2026) Wants to experiment with bringing a human in right after the customer's first reply ("first bite") to the preliminary quote + render, routed by importance: Austin for high-profile/big orders, Bailey and Francis for smaller, simpler ones; plans to agree the design with Claude first, then get Bailey's and Francis's buy-in and work it into the daily flow
- [stated] (20 Oct 2026) Has made keeping quote/new-project conversations moving part of Francis's and Bailey's daily tasks: they should answer a customer's latest reply even on threads AI or Austin already touched, and guide customers on paper, foil, Pantone and finish choices, taking risks and learning from mistakes
- [stated] Priority order: 1) bringing in new projects (quotes, follow-ups, giving customers confidence to check out), 2) producing won projects correctly, on time, and shipping them
- [stated] His own habit: pops into the quotes list between other work and answers replies from the oldest waiting to the newest, since longer waits are harder to close
- [stated] (23 Oct 2026) Wants agent replies on quotes to feel human, even "superhuman": like someone properly listened and found the correct answer, never so instant it reads as a bot, accepting a little delay for that; open to checking quotes hourly if it wins money or customer satisfaction, but still wants AI spend kept in check; once quotes become orders, humans should get more involved
- [stated] (24 Oct 2026) No longer wants one-voice blocking now that agents sign as the Peppermint team: humans and agents should tag-team quotes and orders as collaborative partners, as long as there's a clear record of which comments came from agents and which from humans; wants agent replies about 30 min after the customer writes, spaced like a busy human employee juggling tasks, so clients feel they're always dealing with a human; sees extra token spend as fully justified if it closes more deals; agents should answer obvious/simple questions themselves using all data and MCPs, and avoid time-sensitive promises, especially with already-upset reprint customers
- [stated] (6 Nov 2026) Quoting and other agent teams must not promise unrealistic turnarounds on custom builds (e.g. a crazy-fast custom holiday card); fast-shipping stock/off-the-shelf work is fine to promise quickly; renders must match what we'll actually deliver. On big orders he wants to keep the money and maximize profit while meeting the client's quality and turnaround expectations

---

<!-- source: areas__agent-quote-desk.md -->
---
name: agent-quote-desk
description: Austin's initiative to let outside AI agents (via MCP/API) talk to Print Peppermint's quote agent and feed the autonomous quote pipeline; read when agent-to-agent quoting or the /agents page comes up
sources: [cowork]
aliases: [Agent Quote Desk, agent-to-agent quoting, agents page]
---
- [stated] Wants other people's AI agents to converse with Peppermint's quote-request agent via MCP/API, with submissions flowing into the autonomous quote process (research, spec, render, send via admin)
- [stated] Related to [[pp-ai-estimator]] (Studio V3) — wants these features merged cohesively, not duplicated across chats
- [stated] 2026-10-03: wants to race to be one of the first printers (US/world) with a free public MCP that exposes the whole stack to outside agents — proofing app, Higgsfield production-sim renders, quoting, ordering, materials/Pantone curation and recipe combos — giving a digital agency-conference-room creative pitch to B2C and B2B buyers; sees it as forward-looking alongside the [[trade-program]] (which he still wants built) and good for SEO/AEO/LLM visibility
- [stated] 2026-10-04: decided to merge the [[trade-program]] into the agent MCP/API desk, support Google UCP checkout, and try to get listed in the Claude connectors directory (renders and maybe the vector engine exposed); insists on hard limits/protection so bots can't burn his AI credits

---

<!-- source: areas__quote-inbox-cleanup.md -->
---
name: quote-inbox-cleanup
description: Austin's initiative to clear the ~700-quote backlog in the admin quote list by asking each old-quote customer "still interested?" and archiving dead ones; read when idle quotes, quote archive cleanup or re-engagement emails come up
sources: [cowork]
aliases: [idle quote cleanup, quote cleanup, quote archive cleanup]
---
- [stated] Wants every customer in the long admin quote list contacted one by one (unique, non-spammy copy) asking if they're still interested — yes / no / keep open — to revive lingering opportunities, put Peppermint back in their inbox, and shrink the pile to real opportunities
- [stated] Wanted clickable Yes / No / Maybe buttons in the email; going with reply-word first, buttons later
- [stated] Chose fully automatic sending from the start
- [stated] Switched to Gmail first: first touch is a personal email from the info@ Gmail inbox, sent one at a time / small batches so Google sees normal human mailing — he believes quote-system emails (even 10–14 follow-ups) may be landing in spam
- [stated] Customers with an order since: close the quote if it's a duplicate/variation of the order or clearly dead; if unsure, send a short "still open in your account, can I close it?" note
- [stated] Wants an idle timer so quotes auto-close and archive after ~30 quiet days
- [stated] Would like SMS (Google Voice) as a channel eventually, not now



---

<!-- source: areas__quote-reply-responder.md -->
---
name: quote-reply-responder
description: Austin's initiative for an agent that answers customer replies on quotes/orders within minutes in his voice; read when reply handling, response times, or the responder agent come up
sources: [cowork]
aliases: [Reply Responder, quote reply agent, reply responder agent]
---
- [stated] Wants an agent that watches customer replies on quotes, understands intent (questions, price cuts, added features, extra name sets), adjusts quotes and replies within seconds in his voice
- [stated] Closing levers he wants used: 10% off if paid today, free shipping, quality guarantee (free reprint), links on the public quote page
- [stated] When not confident, the agent should strongly push customers to book a call with Austin or text his 214 Google Voice number
- [stated] Agent may email Hank for production opinions as middleman; never put the client and Hank in direct contact
- [stated] Plans to move from Google Voice to a WhatsApp Business number (Google Voice can't be monitored)
- [stated] Once a quote becomes an order, customer communication happens on the order ticket, not the quote thread; customer replies on a converted quote should be funneled to the order, and converted quotes shouldn't appear in quote "needs attention" alerts
- [stated] (22 Oct 2026) Decided to turn the Reply Responder off: sees it as an old test that duplicates the Quote Closer


---

<!-- source: areas__bank-transfer-large-orders.md -->
---
name: bank-transfer-large-orders
description: Austin's plan to require bank transfer (ideally via Stripe) on larger Print Peppermint orders instead of card; read when payment methods or large-order checkout come up
sources: [chat]
aliases: [bank transfer payments, large order bank transfer, Stripe bank transfer]
---

- [stated] Wants to start moving toward obligating clients on larger orders to pay by bank transfer, hopefully through Stripe; not immediate, but a direction he intends to pursue (Nov 2026)
- [stated] Wants the two Wise business accounts used for bank transfers: Wise EUR for EU customers / anyone paying in euros, Wise USD for dollar payers (North America and everywhere outside the EU); card or PayPal stays as backup if a big client won't wire (Nov 2026)

---

<!-- source: areas__consultation-calls.md -->
---
name: consultation-calls
description: How Austin wants Print Peppermint customer consultation calls scheduled and split between him and Bailey; read when booking, spacing or routing calls
sources: [cowork]
aliases: [customer calls, consultations, call routing, call padding]
---
- [stated] Sees himself as Print Peppermint's best closer; wants to take as many consultation calls as he can, especially big orders/projects
- [stated] Hates cutting a creative conversation short or rushing a customer off a call; wants extra padding (5–10 more minutes) between booked calls
- [stated] On some days, to balance his time and energy, wants less important leads funneled to [[bailey]] instead of him


---

<!-- source: areas__customer-consultations.md -->
---
name: customer-consultations
description: How Austin wants Print Peppermint's booked customer calls run — who takes which calls, and spacing between calls; read when scheduling, routing or reviewing consultations
sources: [cowork]
aliases: [consultation calls, customer calls, call routing, call padding]
---
- [stated] (Nov 2026) Sees himself as Peppermint's best closer and wants to take as many calls as he can, especially big orders; on heavy days, less important leads can be funnelled to [[bailey]] to balance his time and energy
- [stated] Hates cutting a creative conversation short or rushing a customer off a call; wants extra padding (5–10+ min) between calls
- [stated] (Nov 2026) Wants every consultation Google Meet permanently Open, no waiting room, so nobody has to be let in
- [stated] (Nov 2026) Every Google Meet he has set up — customer calls and his own 1:1s with team (e.g. Aurora, Tom) — must be on info@printpeppermint.com, never his personal Gmail, so recording happens and transcripts land in info@'s Drive; applies going forward, don't alter meetings already scheduled
- [stated] (20 Nov 2026) [[bailey]] now takes most customer calls, via Google Meet or her own phone; he'd prefer phone calls go through a company line (Google Voice) and is weighing a shared phone/texting tool the whole team can use without each needing a Google account
- [stated] (23 Nov 2026) Doesn't want calls so late in the evening: the last bookable call starts at 7:30 pm Berlin (one hour cut from the end of the day); considered separate Austin/Bailey availability calendars but "maybe not yet"

---

<!-- source: areas__trade-program.md -->
---
name: trade-program
description: Austin's exploration of a Print Peppermint trade/reseller program for designers, agencies and print shops (plus MENA interest); read when trade pricing, resellers, designer referrals or agency portals come up
sources: [cowork]
aliases: [Peppermint Trade, reseller program, designer trade program]
---
- [stated] Weighing whether a trade program makes sense for Peppermint as a broker — worried that discounting plus extra admin, customer service and QC would leave no profit; wants a data-backed yes/no and wants Claude to push back if it's a bad idea
- [stated] Target trade buyers: graphic designers, ad/web/marketing agencies, stationery and wedding stationery designers, photographers, other print shops
- [stated] Some existing clients already buy and likely resell, and many designers just hand clients off to Peppermint after doing the design; wants to reward and encourage that hand-off behaviour, since one designer/agency brings many clients
- [stated] Program ideas he raised: tiered volume discounts (e.g. 5/10/15%) with more perks as volume grows, possibly a paid monthly membership tier as subscription income, a concierge interview to pre-qualify applicants (freelancer vs big agency) before offering discounts, and an order-focused portal for agencies to manage many clients' projects (like the PK/business-accounts portal)
- [stated] If the answer is go, wants agents to build the trade section: landing page, registration form, concierge pre-qualification
- [stated] Sees the Middle East / Arabic-speaking market (Saudi Arabia, UAE) as wide open with no local capabilities; is in talks with Nadia from Saudi Arabia; wants the site to become multilingual later (separate kickoff)
- [stated] Considers Welcome Stranger (agency) one of Peppermint's best customers; it referred loyal client Royal Lahaina. Thinks the trade program may be better aimed at agencies wanting a trusted print partner to hand high-profile clients to, rather than small-time resellers — wants more customers like that (possible separate kickoff)
- [stated] 2026-10-04: decided to merge the trade program into the agent MCP/API desk ([[agent-quote-desk]]) rather than run it separately
- [stated] 2026-10-05: said it's a go on the trade program ("makes us look big"); max trade discount 15%; launch with no membership fee, then add a paid membership later to keep out non-serious applicants; likes Smartpress-style credits; worried about people joining only to discount their own orders
- [stated] Wants to sell the trade program on features too: members get to use Peppermint's Studio app to ideate on their clients' projects, possibly a white-label version as a member feature
- [stated] 2026-10-07: applications are arriving; wants them auto-approved "for now" (he can review/adjust later), an admin approval + management panel for him and the team, and the discount to scale with volume — asked Claude to set the discount levels from the financials
- [stated] Wants every approved member to get a complimentary sample pack, processed as a normal $0-revenue order so it's a business expense at tax time; plus a welcome/onboarding email and pack
- [stated] Wants to offer members one-on-one coaching/consulting with Austin and the designers (paper, Pantone curation, hot foil, specialty finishes), and Easter eggs that make them feel part of a "secret designer club"; doesn't want features that add heavy admin/logistics time
- [stated] Expects most members to be agency creatives, self-employed marketers, web developers, independent wedding stationery designers and event planners; sees one member bringing 5–30 projects a month; says the program could be retired eventually
- [stated] 2026-10-09: trade discount must come off regular retail pricing, never on top of an already-discounted price; the program's purpose is bringing more orders to Peppermint, "not to make them rich" — protect margin first while leaving resellers room to mark up; recognizes some product types allow a tighter discount than others
- [stated] 2026-10-09: sees resellers' needs as similar to his own (buy from suppliers, resell to end customers) and distinct from corporate/bulk buyers; wants reseller accounts to include markup/pricing guidance and sales training plus an unbranded marketing kit (paper/finish photos, spec sheets, blank starter templates) to help them sell more


---

<!-- source: areas__business-accounts.md -->
---
name: business-accounts
description: Austin's Business Accounts / PK pilot initiative — attracting more corporate repeat-order customers and building them a fast reorder + template-proofing portal; read when PK, Kayla, corporate reorders, team accounts or B2B portal features come up
sources: [cowork]
aliases: [PK pilot, corporate reorder accounts, B2B business accounts, team accounts]
---
- [stated] Calls the PK pilot (Kayla Dunnahoo, PK Companies) a super important project
- [stated] Wants to find and attract more corporate "office-manager reorder" customers — businesses ordering simple, standard cards who choose Peppermint for service and quality; sees them as easy bread-and-butter revenue
- [stated] Feels Peppermint owes these loyal long-time customers a much easier ordering experience after years of website/process changes
- [stated] Goal: Amazon-like reorders (find employee, same art/qty/address, card on file, pay) plus template-based live proofing where only employee info changes; business cards first, other variable-data products later
- [stated] Already added per-order and per-line PO/reference numbers and multi-address shipping at the request of repeat customers like Kayla and Hello Destination Management
- [stated] Said "I trust you" on Claude's portal/UX recommendations and asked Claude to act as the UI/UX expert on how business-account features should be offered
- [stated] (Oct 6, 2026) Kayla has agreed to be the beta tester for the corporate-account portal; after her, roll out to other repeat accounts like PK-style clients and Hello Destination
- [stated] Approved agents doing proofing and print-ready files on PK orders so designers no longer spend time on this repetitive work
- [stated] Sees these accounts as distinct from the trade program: they manage orders for their own organization, not resell
- [stated] Open to a tiered volume program (like 4over's tiers for Peppermint) to attract more such accounts, but doesn't want to give away free money; Kayla has never complained about pricing
- [stated] Wants customer-side feedback spots in the portal (broken, confusing, could be better) and wants Francis and the designers briefed and giving feedback on the new system
- [stated] Wants a Peppermint on-brand name for the program
- [stated] (30 Oct 2026) Wants to explore a self-serve card portal for large organizations (thousands of employees), modelled on a thorough analysis of Brandly's web app: a fixed premium production plan for executives plus an elevated but cheaper plan for staff, real-time proofing, and payment by company card on file or net-terms invoice
- [stated] (3 Nov 2026) Enterprise portal plan: any number of card tiers/brands per company (not just two), no SSO/SAML/SCIM/SOC 2 yet, launch with card on file charged per employee order (net 30 optional), free one-time setup as a loss leader, Quick Ship + custom products (Print.com API for EU), demo customers Solidigm and PK; wants to add a subscription digital card / NFC / dynamic QR contact page alongside it (see [[nfc-digital-profile-idea]])
- [stated] (4 Nov 2026) Wants to interview Kayla again on a recorded call about how her business and ordering process work, and use the transcript to shape the portal's UI/UX, wireframes and flow; feels real user feedback is needed ("sometimes the users take you sideways"); calls her company PK Industries

---

<!-- source: areas__quick-ship-vs-custom-positioning.md -->
---
name: quick-ship-vs-custom-positioning
description: Austin's long-running challenge of positioning Print Peppermint as a custom studio while also selling self-serve Quick Ship products (tiers, nav, regional catalogs); read when site positioning, product tiers, the main nav or Quick Ship vs custom comes up
sources: [cowork]
aliases: [Quick Ship vs Studio vs Custom, product tiers, studio products, positioning]
---
- [stated] Has struggled for ~15 years with making it obvious that Peppermint is known for custom, unique work while also offering self-serve standard products; calls it mission-critical
- [stated] The March 2026 Lovable relaunch had three tiers: Quick Ship, Studio products (curated semi-custom recipes with live instant pricing, e.g. black uncoated double-thick + gold foil), and fully custom (quote request)
- [stated] Finds 4-colour-process Quick Ship products limiting and "kind of boring" for design nerds, but wants their traffic and sales
- [stated] Observes that even with self-serve products on the page, many customers still want to send files, request a quote and talk to a human (the "press check" experience)
- [stated] Customer base is mostly small-to-medium customers who spend more to look big; big brands tend to buy simple and cheap
- [stated] Wants Quick Ship shown by region: 4over products for North America, Print.com products for the EU; custom work shown to everyone
- [stated] Goals: more orders and profit, possibly a clean exit, or the kids running it, or Bailey as manager while he steps back
- [stated] Wants pushback, not a yes-man, on this topic
- [stated] Has used 4over for many years and believes their prices rarely change


---

<!-- source: areas__accounts-receivable-agent.md -->
---
name: accounts-receivable-agent
description: Austin's initiative for an accounts receivable agent ("Helen") that chases unpaid charges, balances, unbilled upgrades and underquotes; read when AR or collections come up
sources: [chat]
aliases: [AR agent, Helen, accounts receivable, collections agent]
---

- [stated] Building an accounts receivable agent for Print Peppermint that catches customers who haven't paid or forgot to pay, deposits without the second half, shipping upgrades not invoiced, and underquotes needing a follow-up invoice
- [stated] Wants it to embody "Helen", the classic office AR manager: firm, professional, thorough, persistent, protecting profit margin without annoying customers or hurting relationships
[line removed: company financials]
- [stated] May integrate Nordic AI into the AR work later
- [stated] For PO/Net-terms customers paying by paper check: start the order on confirmation, book revenue tentatively for the month, and keep an AR reminder to confirm the check landed in Prosperity or Wise
- [stated] Weighing putting the Wise account on invoices/proformas so incoming transfers are noticed more easily than at Prosperity

---

<!-- source: account__areas__pp-quoting-workflow.md -->
---
name: pp-quoting-workflow
description: Print Peppermint client quoting workflow — per-job output format, locked pricing methodology, production auto-flag rules, vendors, and session history (V3 → V4)
sources: [backfill, chat]
aliases: [Print Peppermint, quoting, MASTER QUOTING]
---

## Session
- [stated] Runs numbered "MASTER QUOTING" chat sessions; V4 started 2026-07-22 with a full carry-over block from V3 (~40 jobs quoted in V3 across paper, metal, wood, plastic/NFC, wedding suites, stickers, brochures, hang tags, gift cards, place cards, stationery)

## Per-job output order
- [stated] 1) production read (terse, pressman-direct, flag landmines) 2) tiered pricing table w/ per-card + directional-vs-[[hank]]-confirmed noted 3) minified admin-import JSON 4) very short client reply
- [stated] Then offers Hank confirm spec / Higgsfield prompt as next steps when relevant

## Pricing (locked)
- [stated] Landed = (production + shipping + $30 fixed) × markup; the $30 is folded in BEFORE markup, never dropped
- [stated] Markup: 2.5× standard (60% GM), 2.0× win-the-deal/strategic/volume/trade, 3.0×+ value/wedding/luxury
- [stated] Heavy items (pocket folders, metal, large format, tents, high-volume flat, boxes, prayer cards) = (production × markup) + freight passthrough at cost; freight never marked up
- [stated] Pocket folder reference (9×12 Colorplan-equiv, blind emboss): 250=$420+$220 ship, 500=$540+$440 ship, 750=$650+$660 ship
- [stated] Own specialty estimates run 2–3× hot — treat as directional ceilings pending Hank
- [stated] Benchmark file studio-benchmark-pricing.md = 427 Hank quotes + 598 orders; 2nd foil color = 2× foil delta, duplex = $45 flat once
- [stated] Multi-name/multi-set: price per design × N, no volume break from pooling (distinct plates); shared setup amortizes, never stacked × N; combined-set total on qty field, breakdown in descriptor
- [stated] Design services $150–950 by scope, creditable to order; metal single-card orders $250 minimum, $25 fixed on heavy metal shipping

## Production auto-flags
- [stated] Deboss/emboss won't seat on soft-touch or silk lam (needs uncoated/cotton); spot UV needs coated/lam, clear foil is the uncoated substitute
- [stated] QR codes print only, dark modules on light ground — never foil/UV/emboss
- [stated] Foil min stroke ~0.6mm/1pt; two foils can sit adjacent but not overlap/stack
- [stated] Foil/gilt edges require square corners; painted edges tolerate rounded
- [stated] Emboss/deboss both sides on single-ply telegraphs → duplex
- [stated] AI renders showing gradient/3D/glowing/chrome-bevel foil get reset to flat solid foil
- [stated] 5×7+ exceeds standard die = oversize custom; NFC — metal blocks the chip (plastic back), per-person unique URLs = variable encoding add

## V3 rule updates carried into V4
- [stated] Internal steer, never disclosed to clients: move clients from Scodix/digital raised foil and raised UV toward hot foil + emboss/deboss builds where design and stock allow; where impression won't seat, offer stock flip to uncoated/cotton as recommended and soft-touch/Scodix as fallback
- [stated] No opaque ink passes on specialty card work (no white/gold-tone/screen ink) — use hot foil with pigment foils instead; house palette or custom pigment foil rolls at $50/color
- [stated] Hard copy/printed press proofs not offered by default; if a client insists, $250 minimum, credited to order
- [stated] Client reply tone: extremely short, direct, authoritative bordering on arrogant — no warmth, no enthusiasm, no pricing echo (quote link carries it), one production note max, booking link, signed third-person "Austin / Print Peppermint"

## Data sources / tooling
- [stated] Site and database run on Lovable; wants quoting sessions wired to live product info, customer profiles and order history rather than re-pasted context
- [stated] Has a team he wants working in Claude alongside him (evaluating shared accounts vs. individual ones, and how to control his custom skills across them)

## Honesty rules
- [stated] Never invent live facts — stock availability goes to Hank, FX rates get searched, Berlin does not produce (Hank/China + 4over/US)
- [stated] Search past chats for prior client/quote consistency; reconcile was→now when Hank's real costs land

## Vendors / stock
- [stated] [[hank]] (China, custom specialty), 4over (US Quick Ship/Akuafoil), Navitor (US envelopes), CLF/Minghe (metal/composite), CHENHUI (primary foil supplier); Colorplan/Fedrigoni Materica/Gmund/cotton stocks
- [stated] WhatsApp is Print Peppermint's main channel with vendors and team (possibly clients too); wants a convenient way for Claude to use it. Text/SMS (Google Voice) seen as the universal client channel
- [stated] Sample packs: comped sample pack orders go through the normal workflow to Handy Bindery, where Nicole fulfills them and posts tracking on the order
- [stated] Handy Bindery should always have customer and shipping info for orders headed to them (e.g. from Asia vendors) before the boxes arrive, regardless of order status; wants every stage of order processing kept moving with no chasing
- [stated] Handy Bindery (US) receives orders from production vendors (e.g. Hank/Asia) for fulfillment; policy: Handy should always have the customer and shipping info for orders headed to them, ideally before arrival, regardless of order status
