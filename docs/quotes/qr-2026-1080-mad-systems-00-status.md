# QR-2026-1080 Olivia Callen @ Mad Systems: status

Quote id `1a309101-cc46-47e6-97e4-84771313ae0a`. Mad Systems is an AV / venue-technology company in Orange, CA (madsystems.com). Their logo is "Mad" in red over "SYSTEMS" in white. Contact: olivia@madsystems.com, [phone removed].

## Where it stands (7 Oct 2026, 17:59 UTC)
- **Call 7 Oct:** Austin's call with Olivia went rough. The Gemini notes are in Gmail msg 1a1170198537f416; the full transcript only lives in Google Voice. The call confirmed 4 versions, 2 × 1,000 + 2 × 750, PMS 485 C, and the chip kept clear of the cuts.
- **Requote sent via Ops Bus** (cmd 83956c73, msg 1612ba73). It opens with an apology in Austin's voice and the case for a same-stock duplex (even edge paint). Render ×2 and layout v1 were attached.
- **Old options archived:** internal note e679d579, which keeps the old JSON.

| Option | Price (3,500 cards) | Landed | Multiple |
|---|---|---|---|
| 1. 32pt soft-touch duplex, my pick | **$6,950** | ≈ $2,550 | 2.73× |
| 2. Same card on uncoated (15 % less) | **$5,900** | ≈ $2,290 | 2.58× |

**Landed basis:** Hank's 5 Oct actual for this card without NFC was $310 + $50 @ 1,000. That figure is ×1.35 for soft-touch on both plies, the laminate-spot premium, CMYK, raised UV and laser cutting. On top: NFC ≈ $0.22/card, freight ≈ $180, plus $30.

**The NFC production route is still unproven.** Hank can't do paper NFC. Before accepting payment, confirm a maker through RFQ PP-NFCP-2026-10 (`claude/vendor-rfq/pp-nfcp-2026-10-paper-nfc/00-status.md`), or ask Hank whether his shop can laminate inlays we supply.

## Build (Austin, 7 Oct)
- **Both plies:** white soft-touch, 32pt total.
- **Top ply, front:** muted black C50 M30 Y30 K100. The water illustration is rich black C60 M40 Y40 K100 with raised UV ~50 µm on top. SYSTEMS is reversed to paper white.
- **Laser cut:** "Mad" is kiss-cut through the top ply after bonding. The letters are weeded out; the a/d counters stay.
- **Bottom ply:** PMS 485 C on both faces. The back carries the contact details as white knockout.
- **Edges:** painted 485 C.
- **NFC:** NTAG213 between the plies, bottom-right in front view (the tap mark sits bottom-left on the back).

## Files
- **Customer:** rasters only (render ×2 + layout v1).
- **Print-ready plates v01:** 6 PDFs, on the quote's internal note e9eab68f (quote-attachments bucket).
  - Built with the vector engine: Recraft vector splash, engine clean-up, then potrace.
  - Type was font-fit to her logo: DejaVu/Verdana-style Bold, with SYSTEMS at 184 % width.
- **Pressman:** no fonts or images in the plates; UV sits inside the water.
  - Accepted flags: water tips at 0.25 mm and a UV gap of 0.38 mm (p1). Confirm both with the maker.
- **Scripts:** Cowork scratch only (build.py / export.py / pressman.py / proofsheet.py), not durable.
- **Her own artwork:** never received. The layout was built from her public logo plus the call description, and she was asked to send her water art if she prefers it.

## Next
1. Wait for her reply. If she approves, collect the names, titles, emails, phones and NFC links for V2–V4, and confirm the NFC maker before checkout.
2. If she is silent, normal follow-ups apply (Quote Autopilot owns the follow-ups; this thread was sent by `cowork:mad-requote`).
