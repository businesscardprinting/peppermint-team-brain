# PP-2026-0922 · Aretha @ Law Offices of Aretha Somerville · 10 notebooks + 10 notepads

Updated 3 Nov 2026 ~14:45 UTC (Cowork).
- Latest: customer email sent at 14:39 UTC, without a delivery date (see Customer email). Francis placed the PCUSA notebook order, #917442.
- Earlier the same day (Austin chat "underpriced lesson for the quoting agents"): the real vendor cost came in at $409.19, so this order made ~$36 gross. The reorder price is set below, and the quoting rule changed because of it.

## Final vendor cost (Austin, 3 Nov) · internal only
- PrintingCenterUSA, both pieces: **notepads $223.25 + notebooks $185.94 = $409.19.**
  - Paid by the customer: $445. Gross $35.81 before the $30 fixed (≈ $6 after).
- The quote's landed estimate was $163 for the set (QR-2026-1636, 27 Oct, "Comps: none like-for-like"; notebook cost derived by subtraction). The real cost was 2.5× that.
- **Lesson → rule:** `claude/agent-ops/override-2026-11-03-thin-data-price-check.md`.
  - Price-check against trade printers + retail before pricing any non-card or thin-data build; never below 2.5× real landed.
  - Wired into `claude/pricing/pricing-posture-v1.md` §0.
- Cost-book rows for both pieces are written as SQL in that override file. This chat's permission check refused the DB insert; the weekly pricing calibration (or the next chat allowed to write) inserts them.

## Reorder price (set 3 Nov, for the next quote on this build)
- Landed: notebooks $185.94 + $15, notepads $223.25 + $15 (the $30 fixed split across the two pieces).
- **Floor 2.5× real landed: set $1,100.** Her band (solo law practice, repeat client) is 2.5–2.8×.
- **Our pick: notebooks ×10 $545 · notepads ×10 $645 · set $1,195 (≈ 2.7×).**
  - Run the price check from the override before sending (retail comps for a soft-touch wire-o notebook at 10), and adjust upward if the market is higher.
  - Never at the 2026 price.
- Aretha has already been told the reorder will cost more (3 Nov customer email).

## DECISION (Austin, 3 Nov ~13:30 UTC)
- **Notebooks → PrintingCenterUSA.** New US vendor, approved by Austin. In vendor_directory as `printingcenterusa` (production/active/shortlist).
  - Why: the order is late and she's a very good repeat client. Speed over margin; fix the price on the reorder. Hank NOT used.
- **50 inside pages, not 80.**
  - Francis places the order: 5.5x8.5, qty 10, cover 14pt matte + soft-touch, inside 70# uncoated, black wire-o on the left, blind ship to Bowie MD.
  - **Placed: PCUSA #917442** (Francis, internal note 14:23 UTC).
- **CMYK, not spot (Austin).**
  - Crimson: CMYK 0/100/63/29 (the PANTONE 201 C bridge build).
  - Cream look: white paper, pages printed 4/4 with a cream tint 0/4/14/0 on both sides. Lines 0/30/19/9.
  - Inside covers solid crimson (Austin, ~14:00 UTC).
  - So PCUSA Inside Ink = 4/4 and Cover Ink = 4/4.
- **Notepads → PrintingCenterUSA too** (Austin's cost line, 3 Nov: $223.25). Printed front and back; the back is solid cream.

## Print files v04 (current; v03 superseded). Emailed to Francis in Gmail thread `1a1a1ad8a3b72182` (v04 msg `1a1a1b0792285939`)
- All in the order folder `quote-attachments/messages/order-73e20483…/`:
  - `agent-1793714018262-PP-2026-0922_NOTEBOOK_COVER_PRINT-CMYK_v04.pdf`
    - 4 pp: outside front, inside front, inside back, outside back.
    - All crimson. The front has the crest + name knocked out white.
  - `agent-1793714020611-PP-2026-0922_NOTEBOOK_INSIDE-50pp_PRINT-CMYK_v04.pdf`
  - `agent-1793714023044-PP-2026-0922_NOTEBOOK_COMPLETE-54pp_PRINT-CMYK_v04.pdf`
    - Single file in PCUSA's merged sequence: front cover, inside front, 50 inside pages, inside back, back cover.
  - `agent-1793714028840-PP-2026-0922_notebook_print-files_v04_overview.png`
  - `agent-1793714588874-PP-2026-0922_NOTEPAD_FRONT-BACK_PRINT-CMYK_v03.pdf`
    - 2 pp. Front: cream + crest + lines. Back: solid cream.
- v03 notebook files (agent-17937138…, inside covers cream) are superseded; do not use.
- Spec:
  - 5.5x8.5 trim, 1/8 in bleed, TrimBox/BleedBox set; CMYK only.
  - 9/32 in ruling, 24 lines. 7/8 in margin on both sides (PCUSA's binding-side spec, mirrored).
  - 0.6 in crest on the front of each sheet. No hole marks.
  - Cover art = v02 (LAW OFFICES OF) recoloured. The crest sits about 3/16 in right of centre, as on the approved proof, to clear the wire.

## PCUSA wire-o template check (3 Nov)
- Austin's template (`wob_template.pdf`) is PCUSA's generic 8.5x11 template:
  - 1/8 in bleed.
  - Safe zone 1/8 in inside the trim on three sides, 1/4 in on the binding side.
  - Page 1 binds left (fronts); page 2 binds right (backs).
- Our v04 files at 5.5x8.5, measured:
  - Bleed 1/8 in.
  - Front-cover art ≥ 1.3 in from every trim edge.
  - Inside lines 7/8 in from both sides.
  - Crest 0.42 in from the top; lines end 0.83 in from the bottom.
  - Floods run into the bleed.
  - 54 pages (even).
- **Result: the files follow the template. No rebuild.** The notepad file uses the same trim, bleed and margins.

## Customer email: SENT 3 Nov 14:39 UTC
- Posted as cmd de0b07b9 (order_messages 9a407c0d) and emailed (email_send_log `sent` 14:39 UTC).
- Content:
  - We're pushing it through; tracking as soon as it ships; it may arrive in separate boxes.
  - 50 lined pages instead of 80; cover as approved.
  - The next reorder will cost more (it was quoted low).
  - Signed Austin.
- **The delivery date was removed.**
  - The exact-copy retry (cmd 6f41b9aa) was blocked by the content guard: "Vendor hasn't read PP-2026-0922 back yet, so no production or ship window can be promised."
  - The "around November 13–17" sentence was dropped, and the rest went out unchanged. Austin's ask didn't include a date.
- The first send (cmd ed829505, 13:37 UTC) had been blocked by the hours rule.
- Give her a date only after Francis logs PCUSA's ship date (vendor read-back).

## Approved build (proof v2, approved 27 Oct 19:41 UTC, proof cac3ad54)
- Notebook 5.5 x 8.5 in:
  - Crimson soft-touch cover; crest + "LAW OFFICES OF / ARETHA SOMERVILLE" knocked out white (no foil); crimson back cover.
  - 80 lined cream pages, black wire-o.
  - Changed 3 Nov: 50 pages, CMYK, cream via tint, crimson inside covers.
- Notepad 5.5 x 8.5 in: 50 cream sheets, crest + lines in crimson, glued top, chipboard back.
- Paid $445. Gold foil was a +$190 add-on she did NOT take. The "(or gold foil)" in the order line is leftover quote copy.

## Vendor research (3 Nov)
- Notebooks:
  - 4over has no wire-o or coil notebook.
  - Hank: $120 + $35 ship (~$200 landed via Handy).
  - Mr. Ye: ~$195, 17–19 Nov.
  - PCUSA chosen (blind ship direct, ~1 week faster).
- Also checked: Vistaprint, Axiom Print, SinaLite, Printivity, Smartpress, UPrinting.

## Pending
1. Francis:
   - Confirm the notepads are on a PCUSA order too (only notebook #917442 is logged).
   - Approve PCUSA's PDF proofs against the overview.
   - Log the PCUSA ship date / vendor read-back so a delivery date can go to Aretha.
2. Cost-book rows for both pieces (SQL in the override file).
3. Reorder: quote at the reorder price above (set $1,195 pick, $1,100 floor), after the price check.
4. Clean the order-line text ("or gold foil").
