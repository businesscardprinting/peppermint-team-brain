# QR-2026-1313 → PP-2026-0783 · Avi @ Erebor Bank · rush business cards: status

Order `a82f701c-3c93-4032-bba4-dd41409850a7`, paid $1,935 on 7 Oct 21:11 UTC. 5 names × 200, 32pt soft touch, raised gloss EREBOR on a black front, black painted edges, UPS NDA to NY, in hand Wed 14 Oct. Name-count re-prices: `claude/quotes/qr-2026-1313-erebor-6-names-update.md`.

## 8 Oct ~08:20 UTC — MAYDAY: Axiom NDA showed ~$800 (Cowork)
- Austin: the ~$800 UPS NDA from Glendale is unacceptable. He asked for a US vendor close to NY. Edge paint can be dropped and refunded if needed.
- **US sourcing sweep (2 research agents + direct checks), result: no vendor near NY verifiably does 32pt + soft-touch + raised UV by Wed 14.**
  - 4OVER4.COM, Queens (19-41 46th St, Astoria NY 11105, [phone removed] / live chat): the only exact spec match is "Ultra Thick Velvet/Silk Laminated BC", 32/48pt + Raised Spot UV front + painted edge option, BUT 15 business days. Min 250/version: 250 = $282.94, so 5 × 250 ≈ $1,415 before UV/edge/rush. In-house plant; blind ship unverified. Their 16pt velvet raised-UV card is 4–7 days.
  - 4over (trade, Newark NJ plant): raised UV only on 16pt velvet. Primoprint, Printleaf, MOO (18pt Super), Smartpress, ClubFlyers (32pt CORE, no raised UV): none of them do 32pt + raised UV. NYC 16pt raised UV in 2–4 days: Ivy League Stationers (2955 Broadway). Digital City Printing (519 8th Ave) might have Scodix; unverified.
- **Diagnosis:** one box of 1,000 32pt cards is ~7–8 lb, so NDA should be ~$150–250. $800 ≈ 5 separate shipments (one per name) at ~$160 each.
- **Decision sent to Francis** (Gmail reply `1a11a92e1a519269` on thread `1a11a86322cf138b`): stay with Axiom, order as ONE job with 5 versions or ask Axiom to put all 5 names in one box with one tracking number. If combined NDA ≤ $300, place it. If it's over $300, get the 2nd Day Air price with Express ready Mon 12, don't pay, and post both prices for Austin. 4OVER4 is the fallback only if Axiom can't take the order (it costs more anyway). Don't downgrade to 16pt without Austin.
- Austin pinged by push notification.
- Expected cost: Axiom ≈ $527.50 + 24% express ≈ $655 + ~$184 NDA ≈ **$840** against $2,035 revenue. At $800 shipping it would have been ≈ $1,455.
- **Next:** Francis posts the Axiom order #, the production and shipping costs, the ship date and tracking by 12:00 ET (16:00 UTC).

## 8 Oct (Cowork, ~08:00 UTC)
- **Proof v1 APPROVED** by Avi at 06:14 UTC (all 5 names; both email formats are correct). Plates v01 = approved; nothing to re-proof.
- **$100 express sent** on Austin's instruction. Amendment #1 `295b3009-d94c-44a9-97a4-91cfc876ae36`. Order total goes $1,935 → $2,035 once paid.
- **Print files registered:** 7 plate PDFs (FRONT_1-CMYK, FRONT_2-RAISED-UV, BACK_1-CMYK × 5 names). Checked: 261×153 pt page, TrimBox 3.5×2, DeviceCMYK, 0 fonts.
- **Francis:** internal note `d9afcdb7` and Gmail `1a11a86322cf138b`. Axiom Painted Edge Cards #425, **Express**, 5 versions × 200, blind, UPS NDA to Jenny Daly, 40 W 25th St Fl 5. Deadline: placed by **12:00 ET = 16:00 UTC today**.
- **Open:** ZIP (order says 10017, the block is 10010) has no customer answer yet. The amendment payment is pending. Axiom isn't in the vendor list.

## History (condensed)
- 6 Oct 22:44 UTC: live chat with Austin → quote. Erebor Bank NA = Tier A (trial for 4–7 people, "would order more").
- 7 Oct 00:27 UTC: first quote, 4 × 200 $1,575 NDA. Austin's term: express +$100 if approvals slip.
- 7 Oct 21:02: 5-name quote, 1,000 cards $1,935 NDA. Paid 21:11. SVGs arrived 21:17.
- 8 Oct 06:07: Orders Autopilot proof v1 + plates v01 (build scripts `claude/proofs/pp-2026-0783-erebor/`).

## Vendor + cost basis
- **Axiom Print**, Painted Edge Cards #425: 32PT Coated Cover 2 layers · Soft Touch 2 sides · 4/4 · Raised Spot UV 40µ (front) · black edge · 3.5×2 · square corners. Austin's pick.
- Cost basis: 4 × 200 = $422 (3-day); 5 × 200 ≈ $527.50. Express ≈ +24%. Extra versions $10 each as versions of one job. NDA $184 (one box) is passed through.
- PAY-ATTENTION: EREBOR sits 2.8 mm from the left, right and bottom trim, so cut square. Keep names sorted.

## Lesson
- On multi-name rush jobs from a West Coast vendor, always run the names as versions of ONE job / ONE shipment; per-name shipping multiplies the air freight.

## Side idea (from 6 Oct)
Axiom publishes its pricing formula in each product page's `__NEXT_DATA__`, so it could be a cost-book source for US rush jobs, alongside an Axiom reseller account (15–25% off, blind ship).
