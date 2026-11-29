# QR-2026-1554 · Doug (DL) Jenkins @ Pictura Fragrans · fragrance insert / blotter cards · 00-status

Updated 22 Oct 2026 ~16:45 UTC (Cowork, Austin chat).

## Customer
- Doug Jenkins, doug.jenkins@gmail.com; asked to be written at dl@picturafragrans.com (set as `loop_in_emails`). Came in by live chat 14:49 UTC; Francis pointed him to a call, Austin replied 15:30 he wants a phone touch-base.
- Pictura Fragrans: niche indie extrait house (Bloom Perfumery, ZGO). Small, premium, recurring potential.
- Ask: 22 fragrance cards × 500 = 11,000, collectible/info insert in the bottle box, untreated uncoated cotton so it doubles as a blotter. Two AI mockups (dark: olive/navy stock + gold/white; light: sage/blue-grey + dark ink + gold wordmark).

## Quote SENT 22 Oct ~16:40 UTC (Ops Bus send `00571f45`, msg `93bb5e67`, alternatives)
| Option | 5,500 (22×250) | 11,000 (22×500) | 22,000 (22×1,000) | landed est |
|---|---|---|---|---|
| 1. Cotton, 1 PMS both sides (offset) + gold foil wordmark (pick) | $5,450 | $8,450 | $14,250 | $2,110 / $3,330 / $5,580 |
| 2. Same, letterpress, 16+16 duplex | $9,150 | $14,250 | $24,250 | $3,310 / $5,230 / $8,980 |
| + painted edges matched per fragrance (choice on each) | +$1,450 | +$1,650 | +$2,650 | |
- Size assumed ~3.5 × 4.75 in. Production ×2.9, freight (~85 kg at 11k) near cost. Confidence low–medium; anchors PP-2026-0678, PP-2026-0065, PP-2026-0793.
- In words only: tint flood (seals the blotter, priced on call) and the dark version (all body copy in foil, not recommended).
- Attachments: hero render (3 cards on black stone), foil/ink macro, digital proof v1 (Vigil + In From the Cold, front/back + layer maps). Message pushes a call with Austin tomorrow (/book-consultation).

## Vendor
- VQR-2026-0221 to Hank (system email `01a16475…`): A offset, B letterpress duplex, edge painting; 3 tiers; air + sea to USA. Ship-to city unknown (VQR says Texas as placeholder). Replies asked by Sat 24 Oct.

## Renders: how they were made (lesson)
- Higgsfield out of credits (1.57). ElevenLabs Nano Banana Pro (`gemini-3-pro-image`), flow `mfIHleSVZcKZw0t4X66c`.
- The ElevenLabs flow passes the reference as a **thumbnail**, so a plain "photograph these flats" prompt lost all the text (first 2 renders unusable). What worked: build an exact-art perspective composite locally (`scene.py`), run a materials-only pass, then retouch any garbled small card by warping the real typeset layer back in (back card fixed this way). Macro of a single card held text well.
- Scripts in the chat scratchpad: `proof.py` (flats + proof sheet; fonts Source Serif 4 + Cormorant Garamond from npm @fontsource), `scene.py`, `options.py`.

## Next
1. Fri 23 Oct: call with Austin if Doug books: confirm box/card size, what varies across the 22, bare vs tinted face, budget, ship-to.
2. When Hank answers: fill landed numbers, requote if >15% over the estimate; hold or trim if lower (strategic recurring account).
3. Closer owns follow-ups from here (claim released in the internal note).
