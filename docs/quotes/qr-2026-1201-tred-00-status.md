# QR-2026-1201 → PP-2026-0779 · Dr. Joanna Ayoub @ TRED Foot & Ankle · status

Owner: Austin. Updated 8 Oct 2026 ~18:05 UTC (Orders Autopilot run 131). Quote `ea097600…` · order `032fa88d-5e2f-44a9-b37a-7b0bea720dbd` · dr.ayoub@tredfootankle.com.

## What shipped (7 Oct)
- **Paid $1,575 at 18:38 UTC** (PP-2026-0779). Kept $1,575, no pad (3.3× on ~$477 landed).
- **Final spec:** 3 × 250. Set 1 Dr. Joanna Ayoub, Set 2 Dr. David T. Wong (both DPM, FACFAS), Set 3 QR/Review card (vertical). 32pt white soft-touch (warmer white wanted if available), PMS 7700 C flood both sides, matte gold foil, white = knockout. Doctor cards: gold edge foil, big icon blind debossed on back. Review card: deboss lines off the edges, edges painted PMS 7700 C, back "SHARE YOUR EXPERIENCE" + QR white + foil icon centre.
- Proof v1 19:00 UTC (proof.upload 7abf33f8). Vendor RFQ PP-B-2026-10-0779 to 23 vendors incl. Hank: `claude/vendor-rfq/pp-b-2026-10-0779-soft-touch-cards/00-status.md`.

## 8 Oct
- 13:10–13:15 UTC: 9 tweaks + fonts (IvyMode, Poppins) + QR files. Proof v2 + plates v02 ~13:45 UTC (cmd 7aed9028).
- 16:05 UTC: last tweaks (Board-Certified hyphen ×2; Dr. David T. Wong; Wong title Board-Certified Foot Surgeon).
- **~17:52 UTC proof v3 + plates v03 SENT** (run 131, cmd f82c8b5e, review 22db1ba3). Built by rerunning build kit v02 (0 px diff vs delivered v02), then only the 3 strings; v2→v3 diff confined to those lines. Build kit v03 on the review (proof_v3.py uses the real logo in header + footer; the old typed-header issue is fixed). Pressman PASS WITH NOTES (Wong name ~0.87 mm past the rule end, left as is; serif hairlines ~0.10–0.14 mm, same as v2).
- 17:57 UTC Joanna: "Looks great, thanks! Yes, 393 Dean St, #3A, Brooklyn, NY 11217" → ship-to confirmed (matches the order address). 18:00 UTC asked her to click Approve or reply "approved" (message posted; the email notification hit a 503, she is active in the portal).

## Files v03 (quote-attachments, messages/order-032fa88d-…)
AYOUB/WONG/QR-REVIEW_production_v03.pdf (agent-1791481142833 / -1791481144938 / -1791481146674), production-key_v03.jpg (agent-1791481148479), build-kit_v03.pdf (agent-1791481151116), layer SVGs v03.

## Pending
1. Her explicit approval of v3 → then approve-on-behalf or button.
2. Vendor answers: Hank by Fri 9 Oct 12:00 UTC, others 19:00 UTC. Target ≤ ~$450 production + freight. New vendor = Austin's OK. Cowork picks the vendor; **plates v03** (not v02) go to it.
3. Before press: warm/natural-white board check + PMS photos to her; scan-test the reversed QR on the press sheet. qrco.de is a dynamic link: must stay active on her account.
4. Case study CS-TRED-1 still needs her consent.

## Next step
Orders Autopilot takes her approval; Cowork picks the vendor Fri 9 Oct and hands it over with plates v03.
