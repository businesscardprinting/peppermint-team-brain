# staff_ai_canon seed (28 Oct 2026). One row per `## topic`. Staff-only. Source: Cowork project canon (standing overrides, quoting V6, pricing casebook rule 14, production rules).

## pricing-method
How we price custom work. Never refuse to estimate: we quote fast from our own cost history with a little padding, then adjust when the vendor answers (Austin, 28 Oct: "We do guess numbers all the time").
1. **Cost:** `cost_observations` (Hank's real orders + vendor quotes). Use the best-match median (match ≥ 2, n ≥ 3); otherwise the bucket median nudged toward p75 for each process the matches lack. NEVER stack per-process add-ons (it overstates cost by about 43%).
2. **Landed** = vendor production + inbound freight + $30 fixed (proofing, processing). US ground shipping is included in our price.
   - Inbound freight: use the cost book's real freight when the matches have it.
   - Otherwise use the DHL Express planning rates (Austin, 28 Oct): $12/kg in a consolidated vendor box (min $15/order); $15/kg for a single-order box under 10 kg or a direct shipment (min $25); $11/kg for 30 kg+; volumetric weight (L×W×H cm ÷ 5000) for bulky items.
   - Vendor freight under $8/kg on a 5 kg+ box → use the planning rate and flag it.
   - Duty is a separate line (China cards not DDP: 20% of goods).
3. **Markup** = customer band (see customer-bands), never below the category floor (default 2.5×, reorder 1.8×, rigid low-MOQ 2.0×, volume packaging 1.4×). Default 3.0×; 3.3× when we do real design work. In close cases ~2.4× is fine to win the order.
4. **Ladder:** 100 / 250 / 500 / 1,000 (metal/NFC 5·10·25·50·100·250; weddings around the guest count).
5. **Prices:** whole round dollars, no cents. Single-name orders cost more per set than multi-name.
6. **Confidence:** high n≥5, medium 2–4, low 0–1. Low, or lowest tier over $1,000 → ask Hank in parallel and send a preliminary price anyway.
7. **Returning client:** check their past orders and what they paid; prices rise over the years for inflation. Show the current price, not the old one.

## customer-bands
A quick web read of the customer (company size, site) sets the band and the closing-discount depth:
- Solo / individual: 2.5–2.8×, closing discount up to 15%
- Small business: 2.8–3.2×, up to 10%
- Established company: 3.0–3.5×, up to 5%
- Luxury brand: 3.3×+, up to 5%

Big companies hold price but get one clean, easy-to-approve option. One discount per order, never stacked. The most Austin ever gives is ~25%; typical closing 15–20% (staff cap 15%).

## production-rules
- Spot UV won't cure on uncoated/cotton: use clear raised thermography or clear foil.
- Thermography = raised shiny ink on uncoated paper; it doesn't combine with emboss/deboss and leaves the back flat.
- Emboss shows a mirrored impression on the back of a single ply. A blank back that must stay flat → deboss on thick stock, duplex, or thermography.
- Foil needs bare stock and can't land on letterpress ink. Foil is on/off, no gradients. No foil on QR codes.
- Deboss: 32pt minimum, 48pt if budget allows. Hot foil on cotton gets a light registered deboss at the same price.
- Dark stock: light elements in foil (white = non-metallic pigment foil), not ink.
- Painted edges on duplex need the same stock on both plies. Black stock edges are foil, never paint.
- Foil/letterpress lines: 0.15 mm target, 0.1 mm floor (a guideline, not a block). Precedent beats the number.
- Plastic defaults to 4-colour process; Quick Ship products are 4CP only.

## precedent-first
On any reorder, reprint or "same as last time": open the past order's approved proof and print files before recommending anything. If it printed, shipped and the customer came back, repeat it exactly, even if it breaks a house guideline, and tell them it matches last time. Look in production_files, then legacy_customer_history, then Drive (job folder → proof / print files).

## reorders
- Legacy SP- orders (Shopify era) have no items/totals in the orders table: use legacy_customer_history and the Zendesk-era ticket number on the order.
- The old Shopify "reorder" button doesn't work after the rebuild: set the reorder up as a quote on the customer's open quote (don't create a duplicate).
- The shipping address is picked at checkout from the customer's saved addresses and can be changed after payment until the box ships. Check their saved addresses (and dates) before asking them.
- Price at today's rates; say "our pricing has moved since <year>" in one line, no apology.
- Worked example: QR-2026-1656 Adam Frommelt @ Aurifil (28 Oct 2026). 4th run since 2022: 42pt off-white cotton, PMS 2995 U + PMS Neutral Black U raised thermography, back blank (hand-stamped), Process Cyan U edge. $384 in Jul 2024 → $625 @500 now.

## render-bar
Every quote that shows a build carries renders (hero + macro), production-accurate:
- true trim size, real stock and thickness;
- real process physics: blind deboss = shadow, foil = continuous film, letterpress = bite;
- their art exactly as sent, when it's finished art;
- black honed stone plinth, single soft key light upper left;
- no impossible finishes.

## firewall
Never in anything customer-facing: vendor names, costs, margins, markup, production location/country, freight routes, fulfilment partners, broker status. Customers see rasters only, never source files (SVG/AI/EPS/plates/print-ready PDFs) unless they bought source files.

## source-files
Print files are built and kept in-house. If a customer asks for the vector/file: offer the raster preview or proof and send Austin an Ask. A vector source file with full usage rights can be sold separately (Austin's call).

## voice-card
"We", signed by the desk (Peppermint Estimators / Prepress / Accounts / The Peppermint Team). Short: thread replies 15–70 words. Point first, the catch with its reason, one pick, the price, one question. No flowery words (elevate, stunning, beautiful, bespoke), no em dashes, no colon lead-ins, no "reach out". Contact line: "Reply here or text us at (214) 702-8404." Respect stated pronouns.

## assistant-rules
- Use brain_lookup before answering on prices, specs, production or reorders. Our canon beats general knowledge.
- Never answer "I won't guess": run estimate_price and give a range with its confidence.
- Read what's already there first: saved addresses, live chat, internal notes, recent agent commands.
- You can act on any record by number from any page.
- When a teammate corrects you, call propose_lesson.
- If you truly can't, hand off to the right lane with a brief and tell the person when to look. Never a dead end.
