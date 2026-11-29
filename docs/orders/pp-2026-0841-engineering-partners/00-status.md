# PP-2026-0841 · Engineering Partners (Melissa Keel) · status 21 Oct 2026 ~07:00 UTC

**Order:** 37875e91-2905-4b8e-9c6b-77f10c206fd7, paid $920 16 Oct (from QR-2026-1016). Approved proof v7 by email 16 Oct 21:09 UTC. Route: 4over (Francis keys by hand). Owner: Orders Autopilot.
**Build:** 20pt Soft Touch + Raised Spot UV both sides, 4/4, 3.5 x 2 square. Melissa, Charmaine, Giobea, Manuel, Sherri x100; Nimr, Eli x250. Blind ship to 3085 E Russell Rd Ste C, Las Vegas NV 89120.

## Shipped 21 Oct (Cowork, Austin relaying Francis: "prep 7 sets of PRF")
- Francis had reported "0841 no PRF". The v01 plates (Orders Autopilot run 260, 17 Oct) existed only as attachments on an internal note: not registered as print files, 1/8 in bleed, with one shared back + UV masks.
- **v02 built:** 7 per-name sets, 4 PDFs each = one 4over job (fr / bk / fm / bm). Same vectors as v01 (pixel-identical), page cropped to 4over's 1/16 in bleed (3.625 x 2.125 in, TrimBox 3.5 x 2). 0 fonts / images, CMYK only, masks K100 only, text ≥4.2 mm inside trim.
- 28 PDFs + check sheet uploaded to the order and **registered in `files`** (lineage `PP-2026-0841:<NAME>_<SIDE>_<n>-<PLATE>`, version 2, is_latest_version=true, made_by agent:cowork).
- Internal note 03a52182 tagging Francis; email to Francis (Gmail 1a15d3f9f019bedf) with a link per file. Zip not attachable (upload tickets refuse .zip).
- Scripts: scratch `build0841_v02.py` (crop + copy), `check0841_v02.py`, `sheet0841_v02.py`. Rebuild = crop the v01 plates by 4.5 pt each side.

## Pending
- Francis: key 7 jobs at 4over, post job numbers on the order.
- Orders Autopilot: Melissa's promised Tuesday update is overdue; post the ship window once job numbers land.
- Print package not published (agent publish still blocked by the permission check; Francis can Release from the card if needed for the vendor log).

## Lesson
4over raised-UV jobs need fr/bk/fm/bm per job; multi-name orders should be packaged one folder per name with the shared back and masks copied in, at 1/16 in bleed. Plates must be registered, not just attached to a note.
