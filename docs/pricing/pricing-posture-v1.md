# Pricing posture v1: what we're pricing for, by category and by buyer (Austin, 2026-10-03)

Owner: Austin. Read by: Quote Autopilot (every run, before pricing), follow-up drafter, and anyone pricing a quote. To be wired into Studio/Gus and the Agent Quote Desk next (see section 6).

Read together with `claude/quote-autopilot-playbook.md` section 4 and `claude/quote-autopilot/playbook-amendments-2026-10-01.md` A2/A3. **Floors in A2 still stand** (2.5x landed, 2.0x personal/kids). The only exception is volume packaging, per Austin on 2026-10-03 (section 2). This doc decides *where inside the allowed range* a quote lands and *what we lead with*.

Evidence base: `claude/pricing/quote-price-audit-2026-10-02.md` (6 months, 889 priced quotes).

---

## 1. Two questions before any price

1. **What category is it?** That sets the margin posture.
2. **Who is the buyer?** That sets the offer posture: what we lead with, how many options, how hard we sell the upgrade.

Write both answers in `internal_notes` on every priced quote (section 4). That one line is what lets Austin see in seconds why a price came out where it did.

---

## 2. Category posture

> **Austin, 2026-10-03:** "Packaging is what's cool about it. It's reoccurring... if you get some coffee shops doing custom pouches or some chocolate stores doing boxes, then they start to get dependable, repeatable revenue streams when they have to replenish things." Pricing there is "to make money, but also to win orders and relationships."

| Category | Posture | Markup inside the rules | What we lead with |
|---|---|---|---|
| **Business cards, premium small-run** (hot foil, letterpress, duplex, edge, deboss) | Our core taste product. Premium, but the 100-qty dead zone is real: 100-card quotes win 16% at any price | 2.8–3.3x normal; floor 2.5x | One hero build, single-ply first, upgrades as "+$X". At qty 100, qualify (names? reorder? event?) before adding cost |
| **Quick Ship / public ladders** | Site price is the price. Converts even at 3x market | Site ladder | Speed and mockup |
| **Stationery, note cards, postcards, wedding** | Price-sensitive (10–12% win). Lean | Floor 2.5x, lower end of range | Lean build; wedding band $265–545 as the anchor; upgrades as "+$X" |
| **Metal / NFC / plastic** | Premium, but >$4/card wins 16% | 2.5–3.0x | Our own site NFC ladder as the reference point |
| **Packaging, small run** (<~500 units, custom finishes, gift/retail boxes, specialty pouches) | Premium craft, still a door-opener for replenishment | 2.5–3.0x | The build plus a line: "reorders from $X each, no new tooling" |
| **Packaging, volume** (boxes, rigid/magnetic, pouches, mailers, labels at 1,000+ per SKU) | **Strategic, recurring. Price the first order to win; earn on reorders** (tooling is paid once) | **1.3–1.6x landed allowed.** Park in Needs you with `pricing_category = packaging_volume` and a brief, never auto-send | Delivered price vs factory-direct: "about X cents above factory once freight, duty and risk are in, plus samples, proofing, QC photos and one person accountable." Always ask annual volume and replenishment cadence; always quote the reorder price |
| **Reorders** | Per A2: last paid price + ~5–7% per year, then check ≥ floor | — | Speed, "same as last time" |

Benchmarks for packaging: factory-direct (Alibaba) and North American brokers (Cubit, Expert Custom Boxes, etc.). See `claude/quotes/qr-2026-1252-packaging-sourcing-2026-10-02.md` for the worked example and comp table.

---

## 3. Buyer posture (size and type of customer)

> **Austin, 2026-10-03:** "I used to always think big organizations have more money and should be able to pay whatever you quote them. In some cases, that's true... Often, the bigger an organization gets, the tighter and more controlled the budget gets, the more approvals they have to get to spend money. The less likely they are to pay a premium for fancy printing because they're already big and famous and rich. They don't need to. It's more like the small and medium up-and-comers who are trying to establish themselves... They need to do everything fancy and big, and we capitalize on that."

| Buyer | Signals | Where in the range | How to sell |
|---|---|---|---|
| **Up-and-comer** (new or growing small brand: founder, boutique, café, chocolatier, studio, DTC startup, realtor or consultant building an image) | Founder/owner title, small team, recently launched site or Instagram, "rebrand", "launch", "opening", Studio session with big creative asks | **Upper end: 3.0–3.3x** on dimensional builds | Lead with the hero build (the "sexiest" one), the render, the story of the finish. One tasteful upgrade line. This is where premium lands |
| **Established small/mid business** (one or several locations, real team) | Company domain, staff list, team-card sets, office manager ordering | **2.7–3.0x** | Reliability, consistency, team sets (A3 multi-set pricing), easy reorders |
| **Large org / enterprise / institution** (big brand, university, hospital, government, corporate) | Procurement or assistant ordering, "PO", "W-9", "vendor setup", "net 30", "need approval", "need three quotes", brand guidelines PDF, 1,000+ employees on LinkedIn | **2.5–2.7x.** Large multi-item orders may go below 2.5x per A2 (logged reason) | **Don't assume deep pockets.** Clean, competitive recommended build near market; premium options as "+$X" only. Make approval easy: one clear page, exact specs, PO/invoice/net-terms ready, volume tiers. Longer follow-up spacing; never wide option ladders |
| **Exception: luxury, fashion, hospitality, beauty brands of any size** | Brand image is their product | Upper end | Treat like an up-and-comer: premium is the point |
| **Agencies and designers** | Agency domain, "my client", white-label asks | ~2.5x (relationship, per playbook) | Trade posture, fast, white-label, repeatable |
| **Individuals / personal / kids / hobby** | Gmail, personal occasion, small qty | Floor 2.0x, lean | Lean build, warm tone |

**How to tell:** email domain, the company website and public LinkedIn size (web search is allowed, website/public pages only, per playbook section 2), the requester's title, the words in the request, quantity and number of names, prior orders, and Studio session tone. If unsure, default to **established small/mid** and say so in the note.

---

## 4. Why prices came out "ridiculously high", and the self-check that prevents it

The 2026-10-02 audit found the cause. **It is not the floor; it is the cost stack under it:**
1. Benchmark adders stacked and padded (duplex +30%, foil pass, emboss die, $30 fixed, shipping), none vendor-confirmed, then the full multiplier on top of the padding (and on QR-1144, on top of a shipping passthrough).
2. Duplex added by default to builds the customer didn't ask for.
3. Non-business-card formats (5x7, 4x6, A2, folders) priced by scaling business-card benchmarks by area.
4. Wide option ladders and 100-qty premium quotes at $4–6 per card.

**So, on every price-bearing quote:**
- Build an honest landed cost: no padding on each adder, no markup on shipping passthrough, single-ply unless the customer asked for blind/deboss with no show-through.
- Apply the category + buyer range above.
- **Market check:** compare the recommended price at the customer's quantity with (a) our own public site/QS price for the nearest build and (b) the nearest comp in `claude/competitors/price-matrix-2026-10.csv`. If it's **over 1.5x either one**, or a business-card rec at qty 100 is **over ~$400 or over $4/card**, don't send it: park it in Needs you with a brief. Never "fix" it by going below the floor.
- Write one line in `internal_notes`:
  `POSTURE: category=<…> · buyer=<…> (signals: …) · landed=$X (basis: vendor|cost book|benchmark) · markup=Y.Yx · vs site=$S (r×) · vs comp=$C <name> (r×) · rec=$P @qty`
  When Austin says "this is too high", this line shows in one glance whether it was the cost basis, the markup, the buyer read or the build choice.

---

## 5. Feedback that changes this doc

When a human corrects a price (Agent Console reject, edit, or a note), the agent records **which input was wrong**: cost basis, an adder, the markup, the buyer read, the category read, or the build/option choice. Patterns that repeat 3+ times become an edit to this doc (proposed in the weekly run report; Austin approves). `lost_reason` gets filled whenever a customer cites cost.

---

## 6. Where this is wired

| Agent | Status |
|---|---|
| Quote Autopilot (hourly scheduled task) | **Wired 2026-10-03**: the task prompt reads this doc before pricing |
| Follow-up drafter | Reads the playbook; buyer posture affects follow-up spacing only (enterprise = slower) |
| Studio / Gus estimates | **Not yet.** Needs a Lovable change so Gus's estimate tool knows category + buyer posture. Queued for the pricing-brain thread |
| Agent Quote Desk (outside agents) | **Not yet.** Same as Gus |
| Front-end concierge chat | **Not yet.** Same as Gus |
