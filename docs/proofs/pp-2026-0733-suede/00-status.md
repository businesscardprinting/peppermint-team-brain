# PP-2026-0733 · Kaitlyn Judge @ Suede Studio (luxury interiors, Ketchum ID / Bozeman MT) · 2 × 100 business cards (status)

**Order:** paid $265 on 30 Sep 22:20 UTC (from QR-2026-1193, Option 3). 20pt soft touch, 3.5 × 2 in, square corners, CMYK 4/4, green #083630 edge to edge both sides, raised spot UV on the SS monogram only (front). Sets: Kaitlyn Judge (Marketing Manager, x606) 100 + Christa Swanson (Creative Director, x602) 100 (customer asked for "Christa Palecki Swanson" in v2, then back to "Christa Swanson" after seeing it). Customer target in hand was **Wed Oct 14** (no longer promised since v1).
**Owner:** Orders Autopilot (proofing + vendor), from 7 Oct.

## What went wrong
Paid 30 Sep 22:20 UTC, 40 min before the Orders Autopilot's Oct-1 scope line, so no lane picked it up. Staff posted "one of our designers will prepare your digital proof shortly" on 2 Oct and @Tom; nothing followed. Proof v1 went out 7 Oct 11:16 UTC, 7 days after payment.

## Shipped
- **2026-10-07 11:16 UTC: proof v1 + plates v01 SENT** (run 101; cmd 29fc575d, proof fe315347, review acd6862e). Lane 1: SS + wordmark = her own vector paths; layout from her renderings.
- **2026-10-07 ~18:07 UTC: proof v2 + plates v02 SENT** (run 108; cmd 9abf96f2, proof 5f6b1617, review 7dd1957e): Christa Palecki Swanson on 2 lines at 13.5 pt; SS scaled 1.19 → 1.06 top-left anchored; location line tracking 0.09 → 0.08 em.
- **2026-10-07 ~21:10 UTC: proof v3 + plates v03 SENT** (run 111; cmd dfa60a02). Kaitlyn's 20:42 reply to v2: "I like the SS logo placement on this version. We can go back to just Christa Swanson … due to timing we can proceed." v03 = v02 exactly (SS 1.06 top-left, location tracking 0.08 em, Kaitlyn back unchanged) except Christa's back name = one line **Christa Swanson** at 13.5 pt (v01 positions: name baseline 70.8, title 81.6). Separate Pressman pass: 0 fonts / 0 images / no live text, DeviceCMYK only, UV K100 SS only inside the 1/16 in inset, OCR of Christa back exact, real logo on p1. Message asked her to reply "approved" so it goes to production today with upgraded shipping. Files v03 (all in quote-attachments `messages/order-d2dac73b-…/agent-17914070…`): FRONT_1-CMYK, FRONT_2-RAISED-SPOT-UV, BACK_1-CMYK-KAITLYN-JUDGE, BACK_1-CMYK-CHRISTA-SWANSON (PDF) + SVG masters + proof_v03.pdf (p2 = Production Key). v02 superseded.

## Pending
- Kaitlyn's approval of v3 (her 20:42 message predates v3, so not approved on behalf). 12 h nudge ~Thu 8 Oct 09:10 UTC.
- On approval: assign Quick Ship (4over, f040917b) same run, fastest turnaround + upgraded shipping; key-in steps for Francis; ship window in the window fields.
- This first run is her colour reference for a full-team reorder: record AS-BUILT.

## Rebuild
`build0733.py` then `sheet0733.py` (this folder), with env `V=v03 LOC_TRACK0=0.09` (defaults SS_S 1.06, SS_ANCHOR tl; Christa's name follows V: v02 = 2-line full name, v03+ = "Christa Swanson"; override with `CHRISTA_NAME="A|B"`). Inputs: her `.ai` from the QR-2026-1193 thread (`messages/7ce304d8-…/1790790068726-6l6fzj.ai`, signed URL on quote_messages 30 Sep 17:41, valid to 2027) into `in/`; fonts Montserrat 400/500/600 + Cormorant Garamond 500 TTF (Google Fonts CSS → gstatic) into `/home/claude/fonts`; logo `claude/brand/peppermint-logo-dark.svg` → `brand/logo_dark.svg`. Needs pymupdf, uharfbuzz, fonttools, reportlab.
