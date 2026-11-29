# PP-2026-0782 · Argus Digital (Rigney Design) · status

**Order:** PP-2026-0782 (59f4af75-7aa2-480b-9828-9b3214d4f638), paid $105 on 7 Oct 20:16 UTC (cart order). Customer: Stephanie Rigney (Rigney Design, a graphic designer; bought the $8 sample kit PP-2026-0734 on 30 Sep), ordering for her client Argus Digital (Jacob Rigney). **Art Read Lane 1 (hands off), design read grade A** (no upsell, no "Our take").
**Spec (live order):** Raised Foil on Soft Touch Business Cards, 100. 20pt Soft Touch Matte (white core), laminated both sides. 3.5 × 2 in, square corners. Silver raised foil on the front only (`RF-SCX-SILVER`, "Raised Scodix Silver Foil"). 4-day turnaround product. No hard date. No painted edges (20pt white core; edges show a hairline of white). Data note: `product_types` = [hot_foil, soft_touch] looks like a mis-tag (it's raised foil).
**Owner:** Orders Autopilot. **Stage: in production (4over, keyed by Francis).**

## Her file
`Argus-Digital-BC_PP-2026-0782_k60y.ai` (Illustrator 30.8, PDF-compatible, 2 artboards, trim 3.5 × 2 in, 3 mm bleed, all outlined, 0 images, ICC CMYK + spot `FOIL-SILVER`). Layers: `FRONT-CMYK` (rich black flood C60 M40 Y40 K100), `FRONT-Silver Raised Foil` (A mark + swoosh, ARGUS DIGITAL ~12 pt caps, tagline ~6.5 pt), `BACK-Black` (K100 flood, K20 type/icons, K-gradient A mark). No QR.

## Shipped
- 2026-10-07 ~21:15 UTC: proof v1 + plates v01 (run 111; cmd 137ec70c). Asked: back K100 vs rich black front.
- 2026-10-07 22:06 UTC: proof v2 + plates v02 SENT (run 112; cmd 7b5df0b6). Back flood now C60 M40 Y40 K100; front plates identical to v01. Answered raised-foil fit, tagline softness, edges not black (20pt white core).
- **2026-10-07 22:48 UTC: Stephanie APPROVED v2 by button** (proof 9a67b6ce). Status → production.
- **Run 113 (~23:00 UTC): assigned 4OVER (Internal)**, assignment c9c2d201, header synced, not priority, est. ship Oct 14. Confirmation to Stephanie (msg 46dfa822): ships Oct 14–16, ground to Surprise AZ 85388 (window fields set). Internal note cmd 49c50b87 with the 📦 PR package v02 file list + @Francis key-in steps (by Thu 8 Oct 04:00 UTC, after 0733).
- Files v02 in quote-attachments `messages/order-59f4af75-…/agent-17914106…`: FRONT_1-CMYK_v02.pdf, FRONT_2-RF-SCX-SILVER_v02.pdf, BACK_1-CMYK_v02.pdf, FRONT/BACK_master_v02.svg, proof_v02 p1/p2/pdf/customer pdf.

## Pending
- Francis keys into 4over (4-day, raised silver foil front, ground) and posts the job number by Thu 04:00 UTC.
- Set acknowledged_at when the 4over "Job ID" FYI email lands on the thread (no portal login).
- Tracking to Stephanie the day it ships (window Oct 14–16).
- PAY-ATTENTION (Production Key): raised-foil tagline ~6.5 pt, serif tips < 0.5 pt (flag only); K20 back type (cap ~4 pt) knocks out of a 4-colour flood → keep register tight.

## Rebuild
`build0782.py`, `sheet0782.py`, `check0782.py` in this folder; version from env `PP_V` (default v02; `PP_V=v01` rebuilds v1). Input: her .ai from `order-source-files/59f4af75-…/Argus-Digital-BC_PP-2026-0782_k60y.ai`.
