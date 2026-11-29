# RPP-2026-0416 · Jesse Arneson @ Welcome Stranger (client Erin Rouse / Henny NYC) · reprint · status

Internal only. Written 31 Oct 2026 ~10:55 UTC (Cowork, Austin: "super important, figure out what went wrong, email Hank in Chinese and English, expedite today"). Updated ~14:00 UTC (Austin: personal note to Jesse, goodwill, cost split).
Welcome Stranger = top-5 customer (~$20k+ lifetime incl. SP- orders; brought Royal Lahaina).

## The job
PP-2026-0416, paid $1,455, 8 Jul. Shipped 3 Aug (Hank).
- 500 cards 3.5 x 2.5 in, letterpress PMS 447 U both sides, **540g Hyacinth Gray uncoated** (the "Averylily gray", Jesse's pick 9 Jul).
- 1,000 hang tags 3 x 4 in + 1/8 in hole, **PMS 4176 U flood both sides on WHITE** (Jesse 8–9 Jul: "flood of green PMS"), blind **raised** emboss horse logo (Jesse 11 Jul: "emboss (raised)").

## What went wrong (root cause)
1. **Stale spec on the order line.** The quote was built on "540g Colorplan Powder Green" (Hank priced Colorplan). Jesse switched to PMS flood on white; the order line was never updated, the proof just said "540g Stock". Hank printed plain Powder Green, no ink. Run 315 (31 Oct 08:46) repeated "Powder Green" to Hank. Austin's read: a bit our fault, a bit Hank's.
2. **Card stock mislabelled.** Order lines say "32pt SIRIO Sand" (out of stock 8 Jul). The approved proofs (v2 Jul, v3 Aug) say 540g Hyacinth Gray. Run 315 repeated "SIRIO Sand" to Hank.
3. **Emboss art too fine for a deep emboss.** Strokes median 0.34 mm, 10% at 0.21 mm (house min 0.5 mm). Proof p.3 says "Emboss", p.4 says "Deboss". Hank said 15 Aug it can't go deeper; then 19 Sep "embossing not perfect, redo everything".
4. **Requested change never applied.** Jesse 12 Aug: move horse up 1/8 in; we said yes 15 Aug. Reprint proof v3 and plate v03 are pixel-identical in position to the original.
5. **No production record.** RPP had no vendor row and no portal package from 20 Aug to 31 Oct; PRF only as a Drive link in an internal note. Hank never answered 0416 in email (5 Oct–29 Oct status lists). Promised windows (9 Oct, 12 Oct) missed. Stale golden-week hold blocked replies until 31 Oct.
6. Cards: Jesse's 7 Aug complaint: back not centred/straight, uneven impression ("rubber stamp").

## Fix sent 31 Oct
- **Hank:** corrected bilingual brief, replaces the 09:07 email (Gmail `1a1918b9009c55e7`, thread `1a19136f61dd9003`, cc Francis). All 8 files + `RPP-2026-0416_what-changed.png`.
  - Tags: WHITE 540g uncoated, PMS 4176 U flood 2 sides, RAISED emboss from **new plate TAG-FRONT_2-RAISED-EMBOSS_v04** (horse up 1/8 in; strokes +0.16 mm → median 0.51 mm; 0.45 pt stroke added to the outlines, art otherwise untouched), new brass male+female die, 0.6–0.8 mm height.
  - Cards: 540g Hyacinth Gray, PMS 447 U deep both sides, even ink, back centred ±0.3 mm.
  - Asked: status of the Sept redo (discard anything on Powder Green / old die / Sirio Sand); test photos Tue 3 Nov; finished photos Thu 5 Nov; GO; DHL to hub same day; cost of die + paper.
- **Francis:** email `1a1918c8fccb80fa`: WhatsApp Hank; fix order_items stock text; publish package v3 (agent publish and order_items update were refused by the session permission check).
- **DB:** vendor assignment rows `de5cd09a`, `3895c641`, `754d2c68` corrected; internal notes `3d49085b` (root cause) and `72d399a9` (Austin's goodwill approval + Austin hold) on RPP.
- Plate v04: `quote-attachments/messages/order-c96a7e75-cdfd-4850-baa9-f09950f370fa/agent-1793442962537-RPP-2026-0416_TAG-FRONT_2-RAISED-EMBOSS_v04.pdf`.
- Gotcha: at 10:30 UTC the file registrar filed the v04 flood plates and die line under a "TAG-LETTERPRESS" lineage (known registrar naming bug). Same files, nothing new; ignore the labels.
- **Customer:**
  - 09:07 apology + Monday call (msg `670f5d93`, info@ `1a19136f6e1ff419`; went out signed "The Peppermint Team").
  - ~13:55 Austin's personal note, signed -Austin (info@ `1a1924901cc0c8fa`, same thread): sorry, travelling, on it now; what changes; expedited at our cost; **partial refund OR larger credit toward the next project, Jesse's pick**; Monday touch-base by phone or email as he prefers, call optional. Portal copy (cmd `4619ecc7`) was blocked by the money guard; note `72d399a9` records Austin's approval.

## Decisions (Austin, 31 Oct)
- Reprint expedited at our cost. Cost of new die/paper: split with Hank, or we cover it (either is fine).
- Goodwill: partial refund or higher store credit, customer's pick; amount set by Austin Monday.
- Rule in `claude/agent-ops/override-2026-10-31-top-customers-and-stale-holds.md` §4–5.

## Pending
- Hank: redo status + confirmed date. Test photos Tue 3 Nov → GO. When he sends the die/paper cost, propose a split.
- Francis: order_items text, package v3, WhatsApp.
- Austin Monday: touch base with Jesse [phone removed] or email); set the refund/credit amount once he picks. Thread hold `austin` until Mon 2 Nov 18:00 UTC: agents send only Hank date/photo updates before then.

## Next step
Whoever reads Hank's reply posts it on RPP-2026-0416 and checks the test photo against `RPP-2026-0416_what-changed.png` before replying GO.
