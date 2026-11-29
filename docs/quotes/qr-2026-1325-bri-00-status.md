# QR-2026-1325 · Bri @ Bri Koch Creative (brikoch.com): status

Owner: Austin. Cowork chat 7 Oct 2026 (~17:45–18:10 UTC). Thread owner again: Quote Autopilot (handoff note + inbox note `9aab7dbe` posted).

## Who
Bri Koch, solo brand/stationery designer (Omaha, NE; wedding-leaning, soft Pinterest aesthetic), printing for her own client. Came in via live chat 16:06 UTC (chat `25d82c64`). Ask: 3 x 4 in (3 x 3.5 to 3 x 5 ok), coloured paper, white printing both sides, one embossed graphic, 100/200/300. Sent 4 Pinterest refs + the client palette (Bark #554E3C, Moss #9C923D, Oxblood #592A1A, Linen #EADCC7, Khaki #7F694B, Canvas #F4F0EA, Charcoal #2B2926). Final art still with her client.

## What shipped
- 16:58 Austin in chat: "system locked up, give me a minute" (DB restart 16:19–16:26 and load; true story).
- 17:41 Quote Autopilot first quote: Colorplan duplex 32pt, white foil both sides + emboss, $445 / $525 / $595. Hank RFQ VQR-2026-0051 (that build only).
- **18:00 Cowork follow-up (Austin-directed), resend msg with 7 attachments**, command `5010aefd`: apology (record traffic, site stalled), three directions in her palette, education, Mr. King declined. Options (alternatives mode, landed 100-tier on each option):
  1. Colour stock 32pt, big blind deboss + white pigment foil both sides: $445 / $525 / $595 (pick, landed ~$140)
  1b. Same 48pt triplex: $525 / $635 / $735 (~$165)
  1c. Linen stock 32pt, deboss + one charcoal ink: $435 / $505 / $575 (~$130)
  2. Cotton 32pt, blind deboss illustration + gold foil (or gold letterpress / palette ink): $425 / $495 / $575 (~$115)
  2b. Cotton 48pt: $475 / $575 / $680 (~$140)
  3. Emboss, single 20pt sheet, back designed around the mirror: $405 / $465 / $525 (~$105)
  3b. Emboss, duplex 32pt (the 17:41 option, kept): $445 / $525 / $595
  - Floor check: all ≥ $300 GP at 100. Prices are preliminary from our own data; vendor confirms only the picked direction.
- Renders (Higgsfield nano_banana_pro 2k, text-only, placeholder words, no third-party art uploaded): colourways `e6402d38`, oxblood hero `31d7a64d`, cotton gold `99653e2b`, cotton moss `8372ccd6`, khaki emboss `aeb0bd53`, emboss front/back `6c2942d4`. Rejected: `ed815071` (garbled back text), `7e4f2b70` (emboss read as deboss), `80098864` ("LUXURY" text), `d9f39e29` (ply count wrong).
- Die diagram (ours): emboss single / emboss duplex / deboss thick board. Source `cowork` scratch `make.py`; hosted as quote attachment 7.
- **CS-BRI-1** sent to Lovable (`umsg_01m4brm9xnfj0ah0qex72yyxn0`, BUILD, queued behind TRADE-2): anonymised draft case study `designer-brief-deboss-emboss-colour-stock` + diagram on the emboss guide + fix of the wrong emboss show-through line on `/finishes/blind-deboss`.
- Standing override: `claude/agent-ops/override-2026-10-07-designer-briefs-emboss-and-ai-renders.md`.

## Pending
1. Bri's reply: which direction + in-hand date. Then extend the vendor RFQ to that build and requote only if far off (Quote Autopilot).
2. Final art: when it lands, the standard set (2D layout proof + render with her real art composited) on the chosen direction.
3. CS-BRI-1 report: check rehost, ids, part B before/after text. Austin reviews `?preview=1`. Stays anonymised; naming Bri needs her written OK.
4. Trade page: Austin wants an anonymised version on `/trade`. **Don't edit the trade page while TRADE-2 is building** (trade chat owns it). Snippet below for the trade chat to drop in after TRADE-2 reports.
5. IDEAS-INBOX rows not added this run (doc is ~40 KB and project space is at the red band; rewriting it whole risked a failed write). Rows to add next time someone edits it: (a) anonymised designer-brief story on `/trade` (snippet below); (b) "palette-apply the references" as a standard Quote Autopilot move for designer leads with mood boards (now in the override doc §1).

## Trade page snippet (anonymised, web register, for the trade chat)
**Heading:** From a mood board to a client-ready brief, the same day
**Body:** A stationery designer sent us four Pinterest references and her client's palette, with the art still in progress. We rendered each idea in the client's own colours, priced seven versions side by side, explained emboss vs deboss and why white on dark paper has to be foil, and flagged the one reference that was an AI render paper can't make. She forwarded one email to her client and let them choose. Your client stays yours. We do the print homework.
**Link:** `/case-studies/designer-brief-deboss-emboss-colour-stock` once published. Image: the three-colourway render (`colourways`).

## Next step
Wait for Bri. Austin: glance at the CS-BRI-1 preview when Lovable reports.
