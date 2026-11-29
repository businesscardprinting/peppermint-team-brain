# Override 2026-11-11 (Austin, Cowork, on PP-2026-0992 Scott MacRae): **quote in quantity blocks; trade-route tiers = the vendor's run sizes only**

Read with `claude/agent-ops/standing-overrides.md` (newest wins). Applies to the Quote Autopilot, Quote Closer, Estimating Department, Orders Autopilot, live chat, Agent Quote Desk and every Cowork chat that prices or reprices anything.

> "No matter what we're selling, we usually always pitch it back in quantity blocks of 100, 250, 500, 1,000, or more… for our trade print orders… that's how they have it in their system, and they don't do special requests… It's better to just give the client a little extra quantity than they need, or get them to agree to accept a lower quantity." / "For our custom shop projects… you can customize the quantity to exactly what you need. Even still… we usually formulate our quotes in ranges of 100, 250, 500, and 1,000."

## Rules
1. **First quote = blocks, always.** Ladder 100 / 250 / 500 / 1,000 (and up: 2,500 / 5,000 / 10,000) on every product, whatever number the customer typed. Existing exceptions stand: metal/NFC 5·10·25·50·100·250, weddings around the guest count, 4over foil 500 per name (override 2026-10-07). Multi-name orders: the ladder applies per name.
2. **Trade / API route (4over, SinaLite, Print.com, any vendor in the catalog mirror): every tier is a real vendor run size.** Look them up with `select vendor_runsizes('<vendor_code>','<product_uuid>')` (live since 11 Nov; `snap_runsize(runs, qty)` gives the run below and above). Never quote 150, 200, 300 etc. on a product that doesn't run them. Examples: 16pt matte 5x7 card `16PT-PCMATT-5X7` = 100/250/500/1000/2500…; A7 natural envelope `70LBNT-ENUCD-5.25X7.25` = 25/50/75/100/250/500; raised products 100/250/500; painted edge 250/500/1000.
3. **Customer asked for an in-between number (e.g. 150):** quote the run below and the run above (100 and 250), recommend the one above, and say the spares are theirs. Never ask the vendor for a custom estimate on an odd quantity (it costs a day or two).
4. **Customer pushes back ("I only need 150"):**
   - Trade route: "That one runs in 100s and 250s, so it's 100 or 250." Their pick.
   - Custom shop (Hank / China, Romania, metal, plastic, wood, specialty): exact quantity is fine, but re-run the price and give the custom turnaround (about 3–4 weeks, not 3–4 business days). Offer it as a choice, never silently.
5. **Order side:** if a paid order's quantity isn't a run size of the vendor it's keyed to, run the next size up, ship the overrun to the customer at no charge, and tell them once in a plain line. Needs-you only if the next run up costs materially more than the landed cost on the quote. (The assignment guard does this automatically; see App.)
6. **Customer wording** (never name the vendor or the country): "This one is printed in runs of 100, 250 and 500, so we quote those. If you need exactly 150, take 250 and keep the spares, or our custom shop can do an exact count at a different price and about 3–4 weeks." Only when they asked for an in-between number.

## 7. Tag every option's route (added 12 Nov; the guard is blind without it)
On every `quote.set_options` / `quote.send` / `quote.resend`, each option carries:
- `route`: `"trade"` when any piece is built from the vendor catalog mirror or the Quick Ship price book, otherwise `"custom"`.
- `vendor_refs`: for trade options, one entry per piece: `[{"vendor_code":"vendor_a","product_uuid":"<uuid>","component":"card"}, {"vendor_code":"vendor_a","product_uuid":"<uuid>","component":"envelope"}]`.
The server checks trade tiers against the run sizes and rejects odd counts with a message naming the runs; fix the tiers and resend. After QTY-RUNSIZE-2 the server moves these fields to a staff-only store, so customers never see them; keep passing them the same way. On 12 Nov, 0 of 61 option sets since the guard went live carried a route.

## Worked example: QR-2026-1735 → PP-2026-0992
- Autopilot quoted 150 / 200 / 250 (same landed $189 on every tier, i.e. it already assumed 250 runs). Customer paid $495 for 150 sets.
- Neither the card nor the envelope has a 150 run, so both run at 250 (4over jobs J6714109913-001/-002, keyed 11 Nov). Default (Austin silent): no charge, 250 + 250 ship to Scott.

## App
- **QTY-RUNSIZE-1** (built 11 Nov, commit b7cdb59, migrations 0699/0700, published by Austin; live `🤖 QTY LADDER` notes since 11 Nov 17:04): `vendor_runsizes`, `snap_runsize`, Ops Bus trade-tier rejection, admin builder chip + "Snap to runs", assignment guard trigger `trg_runsize_assignment_guard` (next run up, `overrun_qty`, `🤖 RUNSIZE` note, Needs-you over 25% / $50), bridge submit refuses odd counts.
- **QTY-RUNSIZE-2** (sent 12 Nov): route/vendor_refs moved staff-only (firewall), a visible warning when an option has no route, ladder-note false positives fixed (2,500+, metal/NFC ladder, per name), multi-set split in the assignment guard, re-test of the 0700 cost check.

## Encoding status
- This file: done (updated 12 Nov).
- `curation_knowledge` row `8cc3966e-d34c-4a42-b213-faf56f8ccb0e` (layer budget, `austin_stated`, active, source `austin-cowork-2026-11-11-run-sizes`) and `feedback_events` rule_candidate `f9d201d0-65f7-4778-849f-2f0b51b522ce` on QR-2026-1735: written by the Quote Autopilot, 11 Nov ~16:45 UTC.
