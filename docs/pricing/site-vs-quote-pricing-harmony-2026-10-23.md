# Site vs custom-quote pricing harmony: metal, NFC, plastic, wood (audit 23 Oct 2026)

**Asked by Austin, 23 Oct ~21:00 UTC** (after Brian @ Ascenda Arc saw $288 for 25 on the site and got a $445 quote):
> "We need to bring harmony to this frontend versus custom quote flow … My suspicion is our front-end pricing is too cheap, especially if we're having a minimum of 2.5 times landed cost, so I don't mind raising that … We're Apple computers, not Microsoft."

**Status:** findings and a proposal only. **No price has changed.** Site prices are Austin's gate. Any code change goes in the 06:00–12:00 UTC window.

**Sources:**
- `smart_card_ladder_audit()`, which compares the `sn_price_ladders` site ladders with `estimate_smart_card` landed cost;
- `estimate_smart_card` run directly;
- live pages scraped 23 Oct (`/business-cards/nfc`, `/business-cards/nfc/nfc-metal`, `/business-cards/metal`, `/guides/metal/metal-business-cards-cost`).

## Answer: Austin is right. The site is too cheap, and it contradicts itself.

### 1. Below cost or barely above it (fix first)

**White PVC plastic** (`ladder:plastic:white`, the `card.plastic` page, no chip):

| Qty | Site price | Landed | Multiple |
|---|---|---|---|
| 250 | $260 | $229 | 1.14x |
| 500 | $290 | $261 | 1.11x |
| 1,000 | $370 | $435 | **0.85x** |
| 2,000 | $570 | $824 | **0.69x** |
| 5,000 | $1,050 | $1,991 | **0.53x** |

Landed comes from a firm-quote rate, so the confidence is high. **Every sale above about 700 cards loses money.**

**Frosted plastic:**

| Qty | Site price | Landed | Multiple |
|---|---|---|---|
| 250 | $380 | $188 | 2.0x |
| 500 | $410 | $220 | 1.86x |
| 1,000 | $515 | $335 | 1.54x |
| 5,000 | $1,490 | $1,251 | 1.19x |

**NFC plastic**, "from $149 for 25": the 17 Oct note already flagged it at about 1.2–1.4x landed.

### 2. Metal (plain, `card.metal`): under the 2.5x floor almost everywhere

The cheapest variant (tier A matte 0.5 mm) is the one the hub shows as "from" (this is Brian's $288):

| Qty | Site price | Landed | Multiple |
|---|---|---|---|
| 25 | $290 | $121 | 2.38x |
| 50 | $350 | $162 | 2.16x |
| 100 | $475 | $209 | 2.27x |
| 250 | $820 | $454 | 1.8x |
| 500 | $1,330 | $862 | 1.54x |
| 1,000 | $2,350 | $1,678 | 1.4x |

Across all 12 metal variants:
- 25–100 cards sit at 2.1–3.1x;
- 250+ cards sit at 1.4–2.7x.

Of all 84 metal rows:
- 52 of 84 metal ladder rows are under 2.5x;
- 19 of them are also under the audit's own ~2.3x floor (`under_floor`).

### 3. The pages disagree with each other (this is what breeds distrust)

- **Plain metal:**
  - the ladder says $230 for 5, $290 for 25 and $475 for 100;
  - the metal hub says "From $425 for 50";
  - the cost guide says "$375 for 5 and $550 for 100".
- **NFC metal product page:**
  - its headline says "$595 for 100 cards";
  - its own table says $1,195 for 100 ($625 for 25).
- **Our custom NFC metal quote for Brian** (0.8 mm, UV printed both sides, chip) was $445 for 25. That is *below* the $625 on our own NFC metal page.
  - So the custom flow isn't too high; the plain-metal "from" price is too low and gets compared with the wrong product.
- **Wood / NFC wood** ($499 for 50, $1,095 for 250): no ladder in `sn_price_ladders` and no audit coverage. Not checked. A cost row is needed first.

## Proposal (Austin decides)

**A. Reprice the site ladders to premium.**
- Target 3.0–3.3x landed at 5–100 cards, 2.8x at 250 and 2.6x at 500+. Never below 2.5x.
- Round to friendly numbers. These are the engine's own `price_default` (3x) or close to it.

**Plain metal, 0.5 mm matte** (current price in brackets):

| Qty | Proposed (current) |
|---|---|
| 25 | $385 ($290) |
| 50 | $520 ($350) |
| 100 | $670 ($475) |
| 250 | $1,275 ($820) |
| 500 | $2,250 ($1,330) |
| 1,000 | $4,375 ($2,350) |

**Plain metal, 0.8 mm matte:**

| Qty | Proposed (current) |
|---|---|
| 25 | $395 ($300) |
| 50 | $545 ($375) |
| 100 | $745 ($525) |
| 250 | $1,475 ($945) |
| 500 | $2,650 ($1,580) |
| 1,000 | $5,150 ($2,850) |

Brushed-mirror and tiers B/C take the same multiples on their own landed costs. Let the audit function generate them.

**White plastic:**

| Qty | Proposed (current) |
|---|---|
| 250 | $620 ($260) |
| 500 | $650 ($290) |
| 1,000 | $1,045 ($370) |

**Frosted plastic:**

| Qty | Proposed (current) |
|---|---|
| 250 | $525 ($380) |
| 500 | $615 ($410) |
| 1,000 | $870 ($515) |

- **NFC plastic:** re-run at 3x. The 25-card "from" price should land around $250–300.
- **NFC metal:** keep $625 for 25 and fix the "$595 for 100" headline.
- **Wood:** add a cost row, then ladder it.

**B. One source of truth.**
- Every page's "from" line, table, guide and metadata reads `sn_price_ladders` through one helper. No hand-typed prices in copy.
- A nightly SQL check (no AI) flags any ladder row under 2.5x landed and any page string that disagrees with the ladder. It goes to Needs-you, and it doesn't send repeat alerts.

**C. Say what's included, everywhere.**
- On every product page and every quote, one line: "Every order includes a designer who rebuilds your file for print, proofs until you're happy, free shipping, and our reprint promise."
- This is the Apple-not-PC framing. The price buys the service, not just the card.

**D. Custom-quote rule (agents, effective now).**
- When a custom quote is more than 15% above the comparable site price, the first message says why in one plain line. For example: thicker steel, printing on both sides, the chip, design rebuild, or special handling.
- If there's no real reason, match the site.
- This goes into the Quote Autopilot and Closer cards.

## Brian (QR-1569), done 23 Oct
- He was told the $288 is our plain engraved card (0.5 mm, no chip) and that our NFC metal starts at $625 for 25.
- He got Austin's first-order 10% off: 25 for $400.50 (2.6x landed), held to 30 Oct.
- The reply listed what's included: ground shipping, design rebuild, unlimited proofs and the quality guarantee.
- Message 4d22aece was emailed.
