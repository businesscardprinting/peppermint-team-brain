# QR-2026-1915 · Rory Cambra @ The Dial Market Source (Carlsbad CA) · 00-status

Owner: Orders Autopilot (order PP-2026-1088, paid 11 Nov 20:14 UTC, $675 / 500, foil both sides). Quote id 10ce3127-f41b-4ec4-b74a-951b9551bbf5 (archived).

## Latest: 12 Nov 2026 ~12:05 UTC (Austin, Cowork)
- Rory approved proof v1 at 09:03 UTC; order in production.
- Austin: **Hank prints it** (his price better for now; Austin still getting a comparison quote from Bogdan / Luxury Cards himself).
- **Files SENT to Hank by email** from info@ (Gmail 1a1cfa43e3efad31) to 45948664@qq.com, cc Francis: ZIP of the 6 plate PDFs v01 + production key, ZH + EN spec (20pt single ply, double-hit black flood, flat foil 104 + 123M, back 104, no emboss, press order, ship to Handy). Asked him to confirm files OK, price, finish + ship date.
- `vendor.assign` cmd 986f3d8c → Hank Team (vendor bb14a30f) still **pending_approval** ("Auto-dispatch is off"); Cowork's approve call was blocked by the session permission check. Austin or Francis: approve in /admin/agents → Needs you so the assignment shows on the order.
- Note: production key JPG still says "Customer proof v1 pending" and "20–24pt ok"; the email overrides both (approved, 20pt).
- Still open: order tagged "embossed" in product_types (wrong, no emboss); prepress review v1 still "waiting"; holdover question (100 flat cards by 21 Nov) unanswered by Rory.

## Proof v1 SENT 12 Nov 2026, 06:14 UTC (Orders Autopilot run 359, fork P2)
- proof.upload afbecfd1 → proof msg ffb60684 (emailed), review 596f4379; internal note 0bb2c10e.
- Plates v01 (K100 vector, 1/16 in bleed): FRONT_1-PMS-BLACK-U, FRONT_2-HF-CH-104 (Warm Gold: D + dial, crown, rules), FRONT_3-HF-CH-123M (Matte Silver: T M S + wordmark), BACK_1-PMS-BLACK-U (type + band, contact knocked out), BACK_2-HF-CH-104 (Founder, divider, 2 rules), DIE-CUT-R0.125. Files under messages/order-c44a27dd-…/agent-17944639…
- Front = approved quote proof v2 logo, Recraft crisp upscale 4x + potrace per foil (IoU 0.96), ticks/rules trued. Back retypeset (Montserrat 500, Cormorant Garamond 500 italic) at the approved positions; Founder +0.07 mm stroke → hairlines ~0.11 mm (PAY-ATTENTION).
- Build script: claude/orders-autopilot/scripts/pp-2026-1088-build.py.txt.
- Rory asked 00:29 UTC for cards by Sat 21 Nov. Told: foil run lands early December (3 weeks after approval, as quoted); offered 100 flat holdover cards (same design, no foil) on the house. One question: want them?

## Pending / next
1. Approve the Hank assignment in Needs you; watch Hank's reply (confirm, price, dates) within 24 h; WhatsApp nudge from Austin.
2. Holdover yes → Orders Autopilot builds flat CMYK files same run; Francis places 100 × 16pt matte 4/4 to his ship-to same day, tracking on the order.
3. Compare Hank's price with Bogdan's quote when both are in.

## History (quote stage)
- 11 Nov 16:34 UTC quote proof v2: Option A back with Founder, divider and two short rules in gold; foil $675/500 (picked) vs ink $600. Paid 20:14 UTC.
- 10 Nov 20:11 UTC: Austin call; Hyacinth Superfine single ~20pt, PANTONE Black U flood, flat foil Warm Gold 104 + Matte Silver 123m, rounded 1/8 in, no emboss.
