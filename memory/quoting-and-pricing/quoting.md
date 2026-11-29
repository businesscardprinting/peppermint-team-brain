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
