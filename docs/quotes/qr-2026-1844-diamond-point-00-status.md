# QR-2026-1844 · Justin @ Diamond Point Development · holiday cards · 00-status

Owner: Cowork (Austin chat, 6 Nov 2026 ~18:30 UTC). Source: live chat `e700d29e-a100-410f-afad-8591a344bc4a` (Austin talked with Justin 17:38–18:09 UTC and told him the quote comes by email).

**Review page:** https://claude.ai/artifact/6uUXboaCdnL667Nd1qvw3c (renders, proofs, prices with landed cost, draft reply with a copy button). Print pack `DPD_holiday_print-files_v01.zip` was sent in the Austin chat.

## Ask
- Justin's AI concept: a folded holiday card ("Warm Holiday Wishes" over a winter scene of a modern mountain home, a pencil sketch and a thank-you message inside, DP-logo envelopes).
- He's a high-end custom home builder and wants a nice stock. Envelopes with the logo. He leans on us for design.
- 100 pcs (the minimum). Mail-out in the 2nd week of December.
- Austin: rebuild the file, then pitch Quick Ship (4CP + spot UV) vs Custom (blue hot foil title). **Austin reviews before anything is sent.**

## Built (all held, nothing sent to the customer)
- Quote row **QR-2026-1844** (`01343fd5-e69f-4967-8c13-88fda6f7fe97`): `status=new`, `quote_origin=staff`, `staff_request_mode=hold` (autopilot skips it). Internal hold note `02003707`.
- Options:
  - **Custom, recommended:** $1,495 / 100 · $2,095 / 250 · $2,895 / 500.
  - **Quick Ship:** $1,095 / 100 · $1,225 / 250 · $1,685 / 500.
- Art rebuild:
  - Front scene regenerated clean at 4800 px (≈660 dpi at 7.25 in), reframed to 7x5, AI title removed, a snow artifact patched.
  - Title set in Great Vibes. Message typeset in Cormorant Garamond, no orphans.
  - Pencil sketch regenerated and cleaned.
  - DP logo **redrawn from the mockup** as a placeholder. Ask Justin for the real file.
  - Raised UV on the lit windows was dropped: the mask came out blotchy and raised UV domes.
- Print files (600 dpi):
  - outside/inside flats, 7.25 x 10.25, top fold, back rotated 180°;
  - QS raised-UV mask (title + back logo);
  - Custom HF Blue 150-5 mask (title + D);
  - A7 envelope QS flap; envelope masks HF Cyan 144-1 and HF Silver 120;
  - 2D proof sheets v1 (QS + Custom).
- Renders: NB Pro via Higgsfield.
  - Heroes are flat lays: standing top-fold tents rendered as impossible constructions.
  - The Custom hero card edge is still slightly rounded and too thick after 3 re-rolls. Flagged to Austin; an exact composite is offered.
  - The garbled placeholder address on the envelopes was erased by inpainting.
  - Higgsfield jobs: QS hero 7a36c23e (fixed locally), QS macro 7e212366, Custom hero d647bed9 (fixed locally), Custom macro c421429d, inside b5323b76.

## Pricing basis (internal)
- **QS** (4over API costs, 4 business days):
  - Card `16PT-GCSUDSPRUVFR-7X10` (16pt velvet, raised spot UV front, scored 7x10, 4/4): $329.92 / 100 · $339.62 / 250 · $458.47 / 500.
  - Envelope `70LBNT-ENUCD-5.25X7.25` (natural A7, 1-side digital): $76.25 / 100 · $117.83 / 250 · $182.99 / 500.
  - +$30 fixed, then ×2.5 → rounded.
- **Custom:** estimates only, directional. Card prod ~$300 / $380 / $480; foil envelopes ~$120 / $160 / $230; DHL planning freight; +$30.
  - Landed $505 / $700 / $980, ×~2.96.
  - Comps: Aug folded 5x7 cotton foil + emboss 150 = $370 + $35; Oct 5x7 flat soft-touch foil 2 sides 100 = $230 landed.
  - **Hank RFQ needed** before or right after payment.
- Custom deadline: about 3 weeks after approval and payment. To mail in the 2nd week of December, approve and pay by **Wed 11 Nov**.

## Pending (Austin)
1. Check the specs, prices and renders. Then send (copy-paste reply drafted on the review page). After sending, set `staff_request_mode` to null or send, and status to `quoted`.
2. Then: Hank RFQ for the custom build. Ask Justin for the logo file and return address.

## Next
- When Justin picks: final proof with his real logo and address. QS order goes to 4over 7x10 greeting card + envelopes. Custom goes to an RFQ, then the order.
