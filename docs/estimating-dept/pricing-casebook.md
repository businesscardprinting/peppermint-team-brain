# Pricing casebook: Austin's feedback loop

The Estimating Department reads this every run, after the charter. It holds worked quotes, Austin's verdicts on them, and the rules those verdicts produce. When Austin gives feedback on a quote (voice, chat or inbox note), add a case or a verdict line here in the same session. Then turn any repeated lesson into a rule in section 1.

## 1. Rules learned so far
1. **Research the customer before pricing** (Austin, 2026-10-03; sharpened 2026-10-05, see rule 14). Look at their website, the size of the business, and whether it's a solo founder, a small or medium up-and-comer, or a large or public company.
   - The customer read now sets the markup band and how deep a closing discount can go (rule 14 table). Solo founders and individuals get the lean end and the deeper discount; established companies hold price.
   - Up-and-comers who want to stand out still get the premium **build** recommended. Big organisations still get one clean, easy-to-approve option. Neither of these changes the band in rule 14.
   - Record one line in the internal note: "Customer read: …".
2. **No render, no send** (Austin, 2026-10-03, tightened late night after QR-2026-1272: "I care about the 2D, but it's not going to sell the deal"). Higgsfield Nano Banana Pro editorial renders (dark stone plinth, on-brand) go out with every quote. They are what closes it.
   - Multi-piece jobs: render the whole suite (hero arrangement + at least one close-up).
   - The 2D layout is a supporting attachment at most. Never the lead image, never the only image.
   - When the art has personal contact details: rebuild the flats locally with the brand elements exact and neutral placeholder lines ("Firstname Lastname", "[phone removed]") before upload, and say in the message that the contact lines are placeholders. The customer's real personal data never goes to Higgsfield, and that is never a reason to skip the render.
   - When the type won't survive the AI (Arabic, small print, QR codes): render the object and scene with a blank label or card face, then composite the real art in locally with Python.
   - QA each render: per-piece proportions, exact wordmark, nothing folded that isn't. Drop or regenerate failures.
   - **If the safety check refuses uploading customer art to Higgsfield** (it did on QR-2026-1286, 2026-10-03, and on 2026-10-01): don't retry the upload. Generate the scene from a text-only prompt with blank card faces (no customer data leaves us), detect the card corners locally (OpenCV threshold + approxPolyDP), perspective-warp the real flats onto them, multiply by the scene's shading, and add foil with a metallic gradient and a bevel. Because the composite never leaves our machine, it can carry the customer's real art and contact lines. Recipe and code: `claude/art-director/composite/comp_cards.py` (QR-2026-1286 v2, cotton cards).
   - **Render bar (Austin, 2026-10-03, QR-2026-1286 v3): "I'd rather take longer and send them a beautiful, realistic one that's very emotional, even more macro."** A flat composite (art warped onto a blank card) is NOT good enough to send: it reads as superimposed, like old Vistaprint mockups. Every quote render must show the paper texture, the foil's heat-and-pressure grain, the deboss walls and the letterpress pillowing, at Studio V1 quality. Model loyalty: none; use whatever looks most real.
   - **Recipe that worked (QR-2026-1286 v3):** (1) build an exact-art composite base locally (flats with placeholder contact lines, warped onto a Higgsfield blank-card scene); (2) upload the base and run an image **edit**: "keep framing and every element of artwork exactly; change only the materials" + the process vocabulary (felted cotton fibres, matte gold foil pressed in with crisp sunken walls and fine crinkled grain, letterpress bite with pillowed rim, raking key light from upper left); (3) Nano Banana Pro at 4K keeps small text exact; **GPT Image 2.5 (high) gives the best paper/foil texture but rewrote the small tagline twice**, so use it for macros with only large art (B6 + wordmark) and NB Pro for anything with small type; (4) crop the 4K output for detail shots. Generating straight from a flat reference distorted the B6 mark in every NB attempt; always edit from an exact-art base.
   - **Arabic recipe that worked (QR-2026-1270 concepts, Austin: "the design is incredible"):** typeset all Arabic ourselves (Amiri, real shaping, textPath for ring text) into a flat; feed the flat to Nano Banana Pro 2k as reference with "use EXACTLY, letter for letter" and quote any at-risk word verbatim in the prompt (e.g. «للعسل» starts with two lams). Keep the hero calligraphy large and frontal; crop or reject shots where small Arabic is legible but garbled. Hit rate ~50%: generate 2 per shot and QA every word. Details: `claude/quotes/qr-2026-1270-concepts/00-status.md`.
   - QA zoom: read every word at 100% against the flat (the tagline is where models cheat), check the logo shape, check proportions.
   - Scene prompts that composite cleanly: "two blank cards side by side, NOT overlapping, all eight corners visible" (backs shot) and "two blank cards, one resting slightly over the other" (hero). Overlapping cards need an occlusion mask; hide any foil sliver that peeks out from under the top card.
3. **No hard-copy proofs before payment, at any size** (Austin, 2026-10-03; late night: "Please don't offer hard copy proofs. That's not what we want.").
   - No drawdowns, physical colour proofs, press proofs or pre-production samples, paid or credited.
   - Offer instead: the renders, a digital PDF proof after checkout, and the $8 sample pack (free for tier A).
   - **Colour is approved after payment:** we curate the Pantone(s) (most customers have none, and a digital swatch has never been seen on paper), pull it on the actual paper, and send lit photos and/or a short video for their OK. Promise this in the quote as part of the service, not as a product or price.
4. **When Austin's input is needed**, use charter section 4: name @ company, the project, specs, price, how it was built, the artwork image, my recommendation, and the default if he doesn't answer.
5. **Count the art variants from the artwork, then quote every set** (Austin, 2026-10-03, on QR-2026-1286 Bear Six: "make sure you quote them for two sets... when you look at the artwork, sometimes it's clear how many art variants there are").
   - Before pricing, list the unique designs in the files: one front plus N backs with different names means N sets. Business cards, badges and place cards nearly always vary by person.
   - Collapse duplicates first. Uploads often repeat the same art as PNG + PDF (QR-2026-1286 sent 8 files that were 4 designs). Never count a duplicate as another variant, and never ask about one.
   - Quote all the sets the art shows, at the same quantity each, and name the people in the option ("2 names (Mac + Mark)"). Say "per name" in the spec and the message.
   - Treat this as a QA check: the variant count in the quote matches the art.
6. **Multi-set and volume discount, always** (Austin, same message: "the more items on the invoice and the higher the quantity per item, the bigger the discount... one set for the CEO is $500, two sets for CEO and CFO is $470").
   - Price the job, not N copies of the single-set price. Shared plates, setup and one shipment are real savings; pass part of them on.
   - Working scale (judgement, not a formula): 2 sets ~6–10% under N × the single-set price, 3–5 sets ~10–15%, 6+ sets ~15–20%. Deepen the discount as the quantity per set rises (QR-2026-1286: 6% / 8% / 16% at 250 / 500 / 1,000 each).
   - Stay at or above the category floor on landed cost. Never above N × our own public single-set price.
   - Tell the customer in one plain line ("Two sets together come in 6 to 16% under ordering each name alone"). It educates and rewards ordering everyone at once.
7. **Spec change = requote in alternatives mode + rerender** (Austin, 2026-10-03, QR-2026-1286: "When a customer changes his mind or wants to see an alternative set of specs, you requote it, and you can rerender it too... You keep the original option on the side there").
   - Add the new build as a new, recommended option; keep the original option on the quote, unrecommended, so they can compare. Never edit the original's prices in place.
   - Rerender the new build and resend. No asking Austin.
8. **Always a quantity ladder: 100 / 250 / 500 / 1,000** (Austin, same message: "you always quote a range of quantities. I usually do 100, 250, 500, 1,000, no matter what the product is").
   - This overrides the playbook's "max 4 price points / the alternative gets only the customer's quantity" rule.
   - Exceptions: metal, NFC and other specialty pieces where buyers know their count (keep the 5 · 10 · 25 · 50 · 100 · 250 ladder); **wedding invitations**, quoted around the guest count (e.g. 50 / 75 / 100 / 125 / 150), because nobody needs 1,000 invitations.
9. **Hot foil on cotton gets a light registered deboss, at the same price** (Austin, same message: "it's nice to have it debossed a little bit because we can do it pretty much at the same price. Since it's a registered deboss, we just add more pressure when we do the foil").
   - Include it by default on cotton foil builds and describe it as a feel detail ("pressed lightly into the cotton so you feel its edge"), never as an upsell or a line item.
   - Foil + deboss on both sides → spec 32pt duplex (two plies) so impressions don't telegraph.
10. **Fine gold on cotton: foil only what foil can hold.** Hairline rules under 0.6 mm and type under 7 pt can't be foiled as drawn. Either keep them in a flat (non-metallic) gold Pantone matched to the foil, which keeps the design exact, or thicken them to foil-safe weights. Never metallic ink on cotton (it dries dull and brownish). Measure the art before deciding (QR-2026-1286: rules 0.25–0.30 mm, tagline ~5.8 pt).
11. **One owner per customer reply.** Before working a reply, from a scheduled run or a Cowork chat, check for an `🤖 Autopilot reply: working · reply=<id>` claim newer than the reply. If one exists, leave it; if not, post your own claim first. On QR-2026-1286 a Cowork chat and the hourly autopilot answered Mac 42 seconds apart with different prices.
12. **Show rasters, never hand over source files unpaid** (Austin, 2026-10-04, QR-2026-1270: "We always show the client the raster previews or renders, but we never expose them to the source file... unless they have specifically hired and paid us to have access to those source files"). Quotes and orders carry renders, JPG/PNG flats and flattened PDF proofs only. A print order includes the in-house print file, not the editable source package; that is a separate premium deliverable Austin prices, not mentioned before they order. Policy: `claude/policies/source-files-policy.md`.
13. **Taste upgrade on a weak or busy design: show concept directions** (Austin, 2026-10-03/04, QR-2026-1270: "for me to make this high-end, we need to go more minimal, with fewer colors... show them one, two, or three concepts"). When the customer's art fights a premium build (many golds, many colours, clip-art landmarks), keep their quote standing and send 2–3 minimal directions built from their own marks (one gold, at most two colours, awards as type), each rendered, with one plain price line per direction. Effort scales with the customer read.
14. **How every price is built: real cost × customer band, capped by a true comp** (Austin, 2026-10-05: "the better we are at quoting, the more orders we can convert"; "if it's a single entrepreneur, I might discount it more than if it's a big company"). Evidence: `claude/pricing/backtest-2026-10-05.md`. This rule supersedes `pricing-posture-v1.md` §3 bands, playbook §4 benchmark tables, the 2026-10-03 "large orgs lead leaner" line, and the quote-builder skill's add-on stacking.
   - **a. Cost = Hank's real history, never stacked benchmarks.**
     - Look up landed cost in the cost book first (`claude/pricing/cost-book-lookup.md`, table `cost_observations`).
     - Landed = production + freight + $30.
     - Never add per-process add-ons on top: stacking overstated real cost by 43% on multi-process builds in the backtest.
     - Press **Ask vendor** (Hank) on every new spec, and always when the lowest tier is over $1,000 or the cost book confidence is low. Send the preliminary quote anyway. When Hank answers, reprice down if the multiple lands above the band (staying above the floor). Never reprice up after sending unless the spec changed.
   - **b. Customer read sets the band** (one Firecrawl pass per new customer: run `firecrawl_search` on the company name and email domain, then read the homepage, About or Team page and LinkedIn size; about 2 credits).

     | Read | Signals | Markup on landed | Closing discount allowed |
     |---|---|---|---|
     | **Solo / individual** | gmail-type email with no business site; one-person practice; personal occasion | **2.5–2.8×** (target 2.7×) | up to 15% |
     | **Small business** | own site, 2–20 people, single location | **2.8–3.2×** (target 3.0×) | up to 10% |
     | **Established company / firm** | 20+ people, several locations or partners, recognised brand, funded, public, or enterprise/government | **3.0–3.5×** (target 3.3×) | up to 5%, or trim the spec instead |
     | **Luxury / fashion / hospitality / beauty brand** (any size) | brand image is the product | **3.3×+** | up to 5% |
     | **Agency / designer / reseller** | "my client", white-label | **2.5×** (trade) | none on top of trade |

     - Add +0.3× when we do a real design rebuild (redrawn logo, illustration, concept directions).
     - Category floors (`agent_settings.markup_floors`) and the $300 gross-profit line always hold.
     - A personal-email sender with a real business site is read from the site, not the email.
     - Why: in Mar–Sep 2026, personal-email customers won 30% at 2.5–3.0× but only 11–15% above 3.0×. Company-domain customers won 28% at 3.0–3.5× and earned the most per quote there ($111 per quote sent).
   - **c. Market check, only against a true like-for-like comp.**
     - A like-for-like comp means the same stock family (colored-through vs printed, cotton vs coated), the same processes and the same thickness class.
     - If one exists (`claude/competitors/price-matrix-2026-10.csv`, `market-complex-builds-2026-10-02.csv`, or a live Firecrawl check), cap the recommended price at **1.5× that comp**.
     - If none exists, write `comp: none like-for-like` and do not let cheaper, non-matching builds pull the price down. Customers paid 2–3× "market" on letterpress, emboss and painted edge because those comps weren't the same product.
     - Our own public site price for the identical build is a ceiling for one set. If the floor lands above it, quote the floor and flag "site underpriced".
   - **d. Log it, or it doesn't send.** One line in `internal_notes`:

     `POSTURE: read=<solo|small|established|luxury|agency> (signals: …) · landed=$X @qty (basis: vendor|cost book n=…|estimate) · markup=Y.Y× (band …) · comp=$C <name> like-for-like (r×) | none like-for-like · site=$S (r×) · rec=$P @qty`

     **QA hard fails:**
     - no POSTURE line;
     - basis "benchmark" when the cost book has 3 or more matches;
     - markup outside the read's band without a stated reason;
     - price over 1.5× a like-for-like comp.

## 2. Cases

### QR-2026-1209: Don Thomas (Ellis & Thomas, PLLC, Texas law firm), 7-name team set
- **Build:** 32pt navy colored-through duplex, warm gold foil 2 sides, emboss registered to the foil on the shared front. 2 × 500 + 5 × 250 = 2,250 cards.
- **First price $3,895**, from benchmarks: $360 / $280 landed per name × 2.5, which implied about $1,558 landed for the set.
- **Austin (2026-10-02):** "I think we're a bit high." Repriced to **$2,995**.
  - Cost book landed for the set: about $865.
  - Per name at 500: cost book median $198 (n=32).
  - That puts the set at about 3.45×.
  - Market: about the like-for-like average; 14% under our own site price. Resent with a Monday call ask.
- **Lesson:** the overprice came from the stacked benchmark cost, not the markup. Under rule 14 this is an established small law firm (small-business band, 2.8–3.2×), which gives about $2,420–2,770. $2,995 sits slightly above that band, justified by the 7-name design and setup work. If he pushes back, the floor of the closing ladder is about $2,700.

### QR-2026-1270: Nadia (RMAD, Arar, Saudi Arabia), honey jar label, 500
- **Spec:** wrap label of about 8 × 2.67 in (assumed from the art's 3:1 ratio). Textured wet-strength label paper, full colour, gold hot foil on the Arabic calligraphy and the badge ring, registered emboss on the calligraphy, on rolls.
- **Cost basis** (benchmarks only, no vendor number yet):

  | Item | 250 | 500 | 1,000 |
  |---|---|---|---|
  | Production incl. tooling | ~$190 | ~$230 | ~$300 |
  | DHL Express to Arar (from the vendor) | ~$110 | ~$120 | ~$130 |
  | Fixed | $30 | $30 | $30 |
  | **Landed** | **~$330** | **~$380** | **~$460** |

  - Anchor: the buy-now catalog's foil roll label (2×3 in, 500 = $325 retail). Her label is about 3.5× that area and adds an emboss, a second foil area and an international shipment.
- **Price sent:**

  | Build | 250 | 500 | 1,000 |
  |---|---|---|---|
  | Foil + emboss | $895 (2.7×) | $1,095 (2.9×) | $1,495 (3.25×) |
  | Foil only | | $895 (~2.6×) | |

  - Pre-production samples were offered at +$175 (withdrawn 2026-10-03 19:37 UTC, see below).
  - Saudi VAT (15%) and duty (around 5%) are billed to her by DHL on delivery.
- **Render:** none at first send, because Arabic type drifts; a 2D finish map went. → Under rule 2, should have used a composite render.
- **Customer research:** skipped at first send. → Under rule 1, should have done it. She's a designer working for an award-winning wild-honey brand (Manahel Odai, beekeeper Fleih Al-Hazmi, Arar), a small producer.
- **Fix sent 2026-10-03 ~19:37 UTC** (Cowork, msg 70e09d91): two composite renders of her real art (Higgsfield blank-label scenes 5266a92d jar and 7b3734f9 flat; her art composited locally with simulated gold foil and emboss). Withdrew the sample offer as a mistake, pitched the quality guarantee (14 days, photos/video, consultation, free reprint), kept the prices, re-asked for the vector file.
  - Composite recipe (reuse for Arabic, QR and small type): straight-on blank-label jar scene → fit the label's curved top and bottom edges → cylindrical mapping (`u = u0 + asin(x)/2π × k`) → multiply by the blank label's own shading and paper texture → foil mask recoloured gold with a sharper specular, plus an emboss from the mask gradient. Scripts: `claude/art-director/composite/comp_jar.py` and `comp_flat.py`.
- **Concepts sent 2026-10-04 05:07 UTC** (Cowork, Austin request, msg 1a043db0): three minimal luxury directions (01 Black Comb, 02 Tamarisk Ivory, 03 Emerald Arch + lid seal), 4 Nano Banana Pro renders + a flat sheet. Price line: 01 and 02 at the quoted $1,095 / 500; 03 adds lid seals at $265 / 500; print file built in-house on order. Full notes: `claude/quotes/qr-2026-1270-concepts/00-status.md`.
- **Austin verdict (2026-10-03):** the +$175 pre-production sample was a mistake: "There are no production samples. There's a quality guarantee in place."
- **Austin verdict (2026-10-04, on the concepts):** "the prices sound good. The design is incredible." And: never give the customer vector or source files before they pay for them (rule 12). The case study is fine to run (she consented); don't bring it up with her yet.
- **Vendor:** VQR-2026-0016. Reprice when it lands, staying at 2.5× or above. Confirm dyed black label stock + a second (black) foil for 01.

### QR-2026-1272: Hanne Vastveit (Pacific Advisory, SF), stationery suite, 250 / 500 of each
- **Spec:** one soft-white premium uncoated paper family, offset in 2 Pantone inks.
  - Business cards: 32pt duplex, double-hit oxblood flood on the front with the wordmark knocked out; oxblood and navy on the back.
  - Letterhead: 8.5 × 11 in, one side, laser-printer safe.
  - Correspondence card: 5 × 3.5 in, one side, heavy cover stock.
- **Cost basis** (benchmarks):

  | Item | 250 each | 500 each |
  |---|---|---|
  | Business cards | ~$140 | ~$185 |
  | Letterhead | ~$120 | ~$150 |
  | Correspondence cards | ~$90 | ~$110 |
  | Freight | ~$60 | ~$80 |
  | Fixed and handling | $50 | $50 |
  | **Landed** | **~$460** | **~$575** |

  - Anchors: the Hank letterpress 2/2 business-card benchmark (production $180 at 250, $250 at 500; offset is cheaper but the double-hit flood adds a pass), plus the usual short-run 2-PMS stationery costs.
- **Price sent:** $1,395 for 250 of each (3.0×), $1,695 for 500 of each (2.95×).
  - Upgrade to a dyed oxblood duplex card with matte off-white foil: +$275.
  - Offered the $8 sample pack and a $95 Pantone drawdown proof, credited back if she orders.
- **Render:** blocked at first send (flats carry her personal contact details), so only a 2D layout went. → Wrong call.
- **Customer research:** skipped at send. The tier-A score came later from another run: a top SF/Marin luxury agent, small firm with outsized reach, so premium pricing fits.
- **Austin verdict (2026-10-03 late night):** "Every quote needs to go out with a render... the 2D is not going to close the deal." And: no hard-copy proofs; the $95 drawdown was the wrong offer. Price not commented on.
- **Fix sent 2026-10-03 19:11 UTC** (Cowork, msg 748653aa): hand-written tier-A render add-on with 3 renders, all built from locally redacted flats with placeholder contact lines:
  - full suite on the plinth (Higgsfield job 11085373);
  - business-card stack macro showing the thick edge (d80c0396);
  - correspondence cards + oxblood cards (22aeff4f).
  
  The drawdown was replaced with the post-payment Pantone photos/video step, and the free sample kit was restated.
  - Dropped in QA: a flat-lay with a square correspondence card (3e1f520a); a re-try still oversized (e396d866); a shot with a folded letterhead and a pen prop (8b500dd3).
  - Flats and prompts are worth reusing as the suite-render recipe: letterhead base, correspondence card overlapping, oxblood front + back on top, 35° three-quarter view.
- **Vendor:** VQR-2026-0017.

### QR-2026-1286: Mac McKellar (Bear Six Motor Co., Temecula CA), business cards, 2 names
- **Art:** 8 uploads = 4 designs (each as PNG + PDF): one front (BEAR SIX MOTOR CO. wordmark, gold rules), a gold foil mask for the B6 monogram, and 2 backs (Mac McKellar, Founder; Mark Brede, Technician). → 2 sets (rule 5).
- **Deadline:** "2 weeks". Specialty (3–4 weeks + the early-October pause) can't make it, so the recommended build is the Quick Ship raised foil line: raised gold foil on the B6 front and back, 16pt smooth matte, 4/4. Fine gold rules and tagline in a matched gold ink (too fine for raised foil). Front B6 sat ~0.014 in from trim; nudged inside the safe area.
- **Cost basis** (benchmarks, trade estimate; confirm QS trade cost): landed ~$135 / $165 / $290 for 250 / 500 / 1,000 of each (2 runs + ship + $30).
- **Price sent:** $375 / $479 / $869 for 250 / 500 / 1,000 of each. Public ladder ×2 is $400 / $520 / $1,040, so the 2-set discount is 6% / 8% / 16% (rule 6). ~2.8× / 2.9× / 3.0× on estimated landed. The 250 tier is under the $300 gross-profit line but below our own public ladder (exempt).
  - "Go further" line: 32pt hot-stamped gold foil both sides, 500 of each $1,150 (cost-truth landed ~$330 → ~3.5×). Vendor ask VQR-2026-0020 (Hank) prices it.
- **Render:** the Higgsfield upload of the flats was refused by the safety check. Built 2 renders by compositing: text-only Higgsfield scenes with blank cards (jobs 3427e285 hero, 024b9df9 macro) + local perspective warp of the real flats + raised-foil shading. Contact lines were placeholders, flagged in the message.
- **Customer read:** new, small curated 911 dealer (founder + technician), affluent enthusiast clientele. Opportunity B (~48).
- **Austin verdict (2026-10-03, live in the run chat):** quote two sets, make variant counting a standing estimator check, and always give a multi-set/volume discount. Goal: "wow, educate, excite, and close."
- **v2, Mac's reply (19:50 UTC):** he asked for 32pt natural-white uncoated cotton, square corners, hot-stamped gold foil on the large front B6, charcoal wordmark, charcoal contact info on the back with the small B6, rule and tagline in a complementary gold ink, one shared front + 2 backs, 250 each; B6 may move inside trim if its shape stays exact. Asked for feasibility, price, production time, and our view on the back gold.
- **v2 requote (Cowork, Austin-authorised, ~20:35 UTC, msg 34ba5767):** alternatives mode, new recommended option + original QS option kept (rule 7).
  - Build: 32pt natural white cotton duplex; gold hot foil + light registered deboss on the front B6 and the back B6 (rule 9); charcoal ink; hairline rules (0.25–0.30 mm), title and tagline (~5.8 pt → ~6.5 pt) in a flat gold Pantone (rule 10); front B6 moved to 3 mm inside trim, same size.
  - Landed estimate (padded, 2 names, shared front tooling): ~$185 / $230 / $330 / $500 at 100 / 250 / 500 / 1,000 each.
  - **Price: $595 / $795 / $1,095 / $1,495** (3.2× / 3.5× / 3.3× / 3.0×), below our public Studio foil-both-sides price for two names (~$960 at 250).
  - Renders: 2 local composites of the real art (hero front-over-back, scene 36ff94a6; both backs side by side, scene 6787d245).
- **Double send:** the hourly autopilot answered the same reply 42 s earlier (msg 8ed273cd: $895 / $1,150 / $1,695 at 250 / 500 / 1,000, foil on all gold, letterpress charcoal +$195). A clarification (msg 885a50a5) pointed Mac to the lower, current prices on the quote page and offered foil everywhere at the same price (rules thickened). → Rule 11. If he asks for the +$195 letterpress upgrade, honour it.
- **Cost watch:** the autopilot's parallel estimate for the same build was higher (~$320 / $405 / $660 at 250 / 500 / 1,000, benchmark-based; its case note is `claude/estimating-dept/cases/qr-2026-1286-bear-six-cotton-revision.md`). On that basis the live prices are 2.5× / 2.7× / 2.3×, so **the 1,000 tier is the one to recheck when VQR-2026-0020 lands**. On cost-truth (actual Hank jobs run well under benchmarks) it sits near 3×.
- **v3, Austin-directed (~21:20 UTC, msg 17cc3fa8):** Austin judged the v2 composites "quick and dirty" and asked for realistic macro renders, all gold in matte gold foil + deboss (front B6 + rules; back small B6, title, rule, tagline at ~7 pt), and letterpress charcoal recommended "if they have the budget", flat 1-PMS charcoal otherwise. Options now: letterpress $745 / $990 / $1,370 / $1,890 (recommended), flat $595 / $795 / $1,095 / $1,495, QS kept. LP delta matches the +$195 @250 the autopilot had already quoted. Front lockup rebalanced: B6 3 mm inside trim, wordmark moved down 1.3 mm to keep a ~2.9 mm gap.
- **Austin verdict:** render quality was the miss on v2 (now rule 2's render bar); price pending.
