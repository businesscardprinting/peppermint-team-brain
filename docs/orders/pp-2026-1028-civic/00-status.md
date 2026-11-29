# PP-2026-1028 · Chanelle Stults @ Civic Investigations · 00-status

Updated 7 Nov 2026 ~07:05 UTC (Orders Autopilot run 341, fork P5). Previous update 6 Nov ~22:55 UTC (run 340, fork P2).

**Decision (Austin):** Chanelle agreed on Bailey's 6 Nov call to switch to **cold foil**.
- Stock: **32pt MATTE laminated, the feel of the Charlie's Heating & Cooling sample card** (not silk, satin or soft-touch; her 6 Nov 21:14 UTC email). 4/4, black flood.
- 100 cards, 3.5 × 2 in, square corners, **Navy 155-8 metallic foil edges**, all four.
- Paid $495, no price change.

## 7 Nov 07:03 UTC: corrected proof SENT (sheet v5, system v4)
- Chanelle 6 Nov 23:21 UTC: no more changes, waiting for the corrected proof.
- Proof `3e6871f4`, cmd `d12bb8db`, msg `28167912`, review `38d4a048`. emailed:false → Francis forwards.
- Text-only: The Build Paper and Edges lines fixed; art pixel-identical to v4. PRODUCTION-KEY_v05 corrected + PAY-ATTENTION line (confirm cold foil on matte lam before press).
- Message tells her we're still confirming cold foil on the matte stock and will talk before anything prints if not.
- Pressman: PASS WITH FLAGS (stock check open).
- Internal note cmd `f88c19a0`.

## Earlier
- 6 Nov 22:50 UTC: answered her Build-box catch (msg `e46d3ef4`); handoff `fa5d1f73` to Bailey + Austin.
- 6 Nov 18:23 UTC: proof v4 (cold foil) sent on Austin's go (proof `0a2a0c7b`, msg `8ac24e55`). Plates v04 registered (review `c7030d5b`): FRONT_1-CMYK, FRONT_2-CF-SILVER-MASK (squares + face), BACK_1-CMYK, BACK_2-CF-SILVER-MASK (name + rule).

## Build
- Front colour over foil: continuous-tone CMYK at 610 ppi, clipped to the foil, from her locked-in render IMG_6496. K over foil ≤30%. Max TAC 240%. 1/8 in bleed.
- Paper white: wordmark, tagline, title, contacts. Back: name in bare silver foil, blue gradient rule.
- Standing rule: `claude/agent-ops/override-2026-11-06-cold-foil-files.md`.

## Open
1. **Bailey/Austin confirm with production:** (a) cold foil on 32pt MATTE laminated (28pt double-thick laminated counts as 32pt per Austin 8 Oct); (b) Navy 155-8 foil edges on that stock; (c) which stock the Charlie's sample card actually is. If cold foil only runs on silk, talk to Chanelle before anything prints.
2. Chanelle approves → PR package from plates v04 + PRODUCTION-KEY_v05 → submit ONLY once item 1 is answered.
3. Hot-foil draft package `ff9c5c15` (v02) is superseded. Do not publish it.
4. v01 registry mislabels still need cleaning up.

## Next step
Proof nudge if she's silent: 2026-11-07T19:10Z. Stock answer from production (Bailey).
