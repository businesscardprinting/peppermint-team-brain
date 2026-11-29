# RPP-2026-0746 · Josh @ Abalone Art · quality reprint · status

**Parent:** PP-2026-0746 (8e8fd90b), 1,000 raised holo foil cards, $520, made on the US trade line (job J6678114287), shipped 10 Oct to Blaine WA. Josh imported them to Victoria BC himself and paid ~$100 CAD in fees.
**Reprint:** RPP-2026-0746 (1a32e860-e0e7-4c7b-adaf-f411ee62faf9), $0, status proofing.
**Quality case:** QC-2026-0017 (2a4b6c8d), owner Bailey, attribution ours.
**Owner now:** Orders Autopilot (inbox 2ffb54ab). Hold released 24 Oct ~12:15 UTC.

## What happened (measured)
- Josh's file had ABALONE in orange. At quote time he asked for it in raised holo. The Quote Autopilot told him raised foil "needs 0.6 mm" strokes (a pre-House-Spec-v2 rule) and offered to thicken the letters.
- Proof v1 (prepress agent, 5 Oct) thickened the letters 0.12 mm per side. The agent's own note flagged the A counter as tight, but the customer copy said the "insides of A, B and E stay open". Tom graded it 5/5/5.
- Counters on the v01 plate (widest circle): A 0.51 → 0.27 mm, B 0.63 → 0.40, O 1.56 → 1.32. On the cards: A filled on every card, B on some, O clean. That is raised-polymer spread on counters we shrank.
- Fault: ours (agent prepress + promise, human grade missed it). The vendor ran within normal tolerance. Customer: none.
- Honesty check: genuine. One real iPhone photo (20 Oct). The other two images are our own proof page and quote mockup. The defect matches the plate measurements letter by letter. He asked for a reprint, not money for the cards, and proposed the orange fix himself. Box-2 photos requested.

## Shipped (24 Oct)
- 07:23 UTC Orders Autopilot: apology + free reprint + orange pick (cmd c3a18ccc).
- ~12:05 UTC Cowork: QC case, RPP order, item, reprint facts. Parent issue_reported_at set.
- 12:07 UTC proof v2 on the RPP (cmd c346d0eb, proof 43c04f9f, review f9b73473), emailed. It tells Josh: ABALONE orange from his own file, logomark raised holo, back unchanged, "working on a way to avoid the import fees", asks his Victoria address, asks for box-2 photos.
- Plates v02 on the RPP: FRONT_1-CMYK, FRONT_3-RF-SCX-HOLO (logomark = v01 geometry), BACK_1/BACK_3 (= v01), PRODUCTION-KEY_v02. Fallback OPTION-B plates (holo ABALONE 1.30x, counters 0.67/0.82 mm) are an internal note only.
- Pressman: 600 dpi diff, changes only in the ABALONE band. 0 px orange under foil. Logomark narrowest gap 1.2–1.5 mm.
- Emails: Bailey (Gmail 1a16dcf38f8c8c13, Austin asked for her, check due Mon 26 Oct 12:00 UTC); Francis (Gmail 1a16dcf62c684cf1, SinaLite check: holo raised foil? foil bleed vs their 5 mm border? price + date to Victoria; don't key yet).
- Rule: `claude/agent-ops/override-2026-10-24-raised-foil-counters-and-canada-routing.md`.

## Pending
1. Josh: approve proof v2; Victoria address; box-2 photos.
2. Bailey: OK the proof and plates (Mon 26 Oct 12:00 UTC).
3. Francis: SinaLite feasibility (Austin sends him the login). If no holo or no foil bleed → Plan B, the US line (import fees again).
4. Austin: Ask 42f6a3cb, refund the first ~$100 CAD import fee (money, no default).
5. Then: vendor packet per reprints policy §2, finished-piece photo, GO, tracking.

## Rebuild
Scripts were in the Cowork session scratchpad (`build0746_v02.py`, `geom.py`, `composite.py`, `measure.py`). Source = Josh's EPS on QR-2026-1239. Plates and proof are stored on the RPP order.
