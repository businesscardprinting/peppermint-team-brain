# Standing override 2026-10-07: clean print vectors + File Clinic

Source: Austin in Cowork, 7 Oct 2026 (~12:15 UTC), after Francis asked whether the PP-2026-0765 (William @ Between Tracks) print files were "clean or meant to look like that". They weren't. Austin: fix them with the AI vector engine, and build "a system ongoing to prevent these kinds of things", including a way for teammates, admins and later the vendor to flag poor files, ask Claude about them, and regenerate them, "store … the original version in case we don't want to keep overriding it".

Wins over older prepress playbooks where they conflict (PREPRESS-LAW still governs specs, names, plates).

## 1. How the engine must build print vectors (all agents)
1. **Type is typeset, never traced.** Any text in a print file (names, contact lines, taglines, small caps) is re-set as real type, font-matched by fitting candidate fonts to the customer's letter boxes (IoU), outlined. Auto-tracing small type from a raster is a FAIL (it collides letters: 0765 v02 email/web/Howell lines).
2. **Raster logos/marks = engine + true-up, never a raw trace.** Nano Banana Pro flat black-on-white redraw (Recraft `image_edit`, model `nano_banana_pro`), then each letter/shape placed on its approved position (per-letter registration), then geometric true-up: straight edges one line, H/V exact, sharp corners, true curves, circles as circles. Kit: `claude/vector-engine/trueup-kit-v1.md`.
3. **Simple geometry is drawn, not traced:** rings, dots, bullets, rules, waveform bars → exact circles / stadiums / rectangles at measured sizes and even spacing.
4. **Pressman gates added** (fail or flag before any proof or vendor send): glyph gap ≥ 0.12 mm in every type line; no octagonal/wobbly circles; no slivers or specks; foil type ≥ 7 pt; foils ≥ 1 mm apart (flag below); 3 mm safety; no fonts/images in plates; K100 only.
5. Before a vendor gets plates, the agent views them at 400%+ (not only full-card). "Looks fine at card size" is not a pass.

## 2. Live order with an approved proof
- Cleaning files when the look doesn't change is silent (rule of 5 Oct): rebuild, version up (vNN+1), post an internal note with a v-old vs v-new comparison, and send the vendor a "use vNN, discard vMM" production message if the job is already assigned. Never overwrite or delete an older version.
- PP-2026-0765: v03 posted 7 Oct ~12:52 UTC (internal note 🛠️, comparison PNG), vendor portal message f3238099 to Hank (back Thu 8 Oct). v02 stays as the archived version.

## 3. File Clinic (FILE-CLINIC-1, Lovable, sent 7 Oct ~12:55 UTC, build only)
- Where: order page "Print files" card (primary), quote page, `/admin/file-clinic` queue, vendor portal "Request a file change".
- Anyone staff (and the assigned vendor) can flag a plate, ask Claude why it looks that way, and confirm a structured change request. Versions live in `files` (`lineage_key`, `version`, `replaces_file_id`, `is_latest_version`); nothing is overwritten; staff make a version current or roll back; making a new version current on an assigned job notifies the vendor.
- Regeneration is done by the **Plate Room worker** scheduled task (`trig_01UDsqfz4CGCXgjzcotQqgs3`, every 2 h at :56, Opus, gate query first, ≤ ~$3/run). It never makes a version current and never messages customers or vendors.
- While a File Clinic ticket on an order is `queued`/`working`/`ready`, the Orders Autopilot must not send plates to a vendor for that order.
- A `look_change` request needs the customer's re-approval on a new proof before production.
