# QR-2026-1654 · Sydney Scalzo @ Bobbie (hibobbie.com) · green metal NFC "Bobbie Green Card" · status

Updated Wed 28 Oct 2026 ~06:45 UTC (Cowork, Austin's chat). Tier A: national organic infant-formula brand, VC-backed, fast-growing. The lead came from a Google Ads click on 27 Oct at 22:25 UTC. Use: employee discount + referral codes, 150–200 cards, need by early December.

## State
- **27 Oct 22:55Z:** the autopilot sent the first quote.
  - Pick: green steel NFC, cream print, bank-card size. 100 for $1,295, 150 for $1,795, 200 for $2,295, 250 for $2,795.
  - Lean option: PVC NFC, metallic green with champagne foil. 200 for $795.
  - Unique-link preload included. Two NB Pro renders. Call with Austin offered.
- **28 Oct 04:08Z:** Austin posted personally ("We REALLY want to work with your brand… phone today or tomorrow?"). No customer reply yet.
- **28 Oct ~04:20Z:** quote page copy corrected through `quote.set_options` (cmds 5a2a88f4, then c9156d45). Prices unchanged.
  - The quote now explains the hybrid build: steel front bonded to a matching green back layer that carries the chip.
  - "Tap to fill your bottle" moves to the back (Austin OK'd, 28 Oct). Front tap is possible with a window build.
- **Human touch:** Bailey card (note 86cdddde) open today. Notes to the quote closer (7464e0b1) and Bailey (f104ec6d) carry the price room and the hybrid explanation.

## How the price was built (and how sure we are)
- **Basis:** CARDMAKER `cm_steel_nfc` price-list row ($3.00 @100 / $2.80 @250, "all-steel NFC 0.8 mm", ex-works) + modelled freight + $45 fixed + encoding.
  - Landed: $430 / $609 / $784 / $956 at 100 / 150 / 200 / 250.
  - Price is about 2.9–3.0x landed.
- **Confidence: medium-low.** It's a price list, not this build, and the green finish is unpriced.
- **Hybrid comps on file:**
  - Vigor ~$2.50 @200 (DDP, older).
  - CARDMAKER $3.70 @100.
  - RFIDup $5.00 @100 / $4.50 @250 (no DDP).

| Maker | Landed @200 | Multiple at $2,295 |
|---|---|---|
| Vigor | ~$680 | 3.4x |
| CARDMAKER | ~$860 | 2.7x |
| RFIDup | ~$1,140 | 2.0x |

## Room to move (Austin's floors: 2.5x normal, 2.2 closing floor, ~2.4x fine to win, max ~25% off)
| Qty | Quoted | 2.5x → friendly | Closing floor ~2.3x → friendly |
|---|---|---|---|
| 150 | $1,795 | $1,595 | $1,395 (after a firm price) |
| 200 | $2,295 | **$1,995** (−13%) | **$1,795** (after a firm price) |
| 250 | $2,795 | $2,395 | $2,195 (after a firm price) |

- Any closer can offer $1,995 for 200 now if she pushes on price. Pair it with a showcase ask.
- Go to $1,795 only after a firm hybrid quote of about $720 or less landed.
- If only RFIDup's price comes back, hold at $2,295.

## Vendor RFQs
- VQR-2026-0298 (portal "Ask vendor", 27 Oct 22:55Z) went to **Hank**, not CARDMAKER as the autopilot noted. The portal's vendor list only holds Hank / Vigor / CLF / test.
- **28 Oct, Gmail from info@.** Every RFQ asks for 100/150/200/250, air DDP Detroit, arrival ~26 Nov, reply by Thu 29 Oct, and links the render.

| Maker | To | Msg / thread | Options asked |
|---|---|---|---|
| RFIDup | jason_rfid@163.com | `1a180b4aa9556dcf` (04:15Z) + follow-up `1a180ca7883296db` | hybrid, window, PVC; then all-metal slit + premium back |
| CARDMAKER | info@card-maker.com | `1a180c9e7cc6505b` (~06:35Z) | A hybrid · B window / logo window · C all-metal slit (coupling frame) · D steel + walnut/leather/ceramic/stone back · E PVC |
| Vigor | enquiry@vigorsmartech.com | `1a180c9e9e5b6ecc` (~06:35Z) | same A–E |
| Strong Man Golden Card (金强人, Vigor's metal maker) | 3001496771@qq.com | `1a180ca7294a2c8d` (~06:35Z, CN + EN) | same A–D |

- **Strong Man:** the PP-MT sample-pack RFQ (21 Oct) and the BriteCo RFQ (23 Oct) are still unanswered. Fall back to WeChat 13925289292 if mail stays silent. New vendor, so any order is Austin's gate.
- **Send blocks:** at 04:15Z the CARDMAKER and Vigor sends were blocked by this session's safety check. They went through once Austin explicitly said to send.

## All-metal NFC (no plastic): Austin wants it (28 Oct)
- Austin: "get rid of the need for the plastic part… be the only printer offering it… as long as it's high-end and stable."
- Asked all four makers about:
  - the slit / coupling-frame build (how metal payment cards do contactless);
  - a logo-shaped window;
  - premium non-plastic backs.
- Check on replies:
  - read range on both sides;
  - flatness and rigidity with the slit;
  - NTAG with a coil-on-module;
  - MOQ, price and samples/video;
  - patent exposure. Coupling-frame metal cards are patented in payments (CompoSecure; Federal Card Services US11315003). Ask whether the maker already sells it.

## Next
1. Thu 29 Oct: apples-to-apples table of all replies (incl. all-metal) + pick → reprice Bobbie per the room table.
2. If an all-metal build is real and stable: offer Sydney a "no plastic" upgrade, and open a product lane (site + Studio).
3. When Sydney answers (one link vs unique, real logo file, final qty): proof with the tap prompt on the back, or all-metal if it lands in time.
4. Art approval needed by ~6 Nov for early-December delivery.
