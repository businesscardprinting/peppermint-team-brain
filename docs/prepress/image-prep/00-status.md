# Image prep for photos of artwork · 00-status

Owner: Austin. Started 2026-10-05 (Cowork, Austin chat). Lane: Prepress (Orders Autopilot builds, designers grade).

## What shipped (5 Oct)
- 4 Firecrawl research passes (~100 sources): `research/research-1-traditional-offset.md`, `-2-fine-art-repro.md`, `-3-modern-standards.md`, `-4-automation.md`.
- **SOP v0:** `image-prep-sop-v0.md`. Faithful by default, Enhanced opt-in, deterministic pipeline, profile table, metallic notes, QA gates, test plan.
- **Test harness:** `prep_v0.py` (Pillow ImageCms + scikit-image; profiles from the ICC registry: GRACoL2013_CRPC6, GRACoL2013UNC_CRPC3, PSOuncoated_v3_FOGRA52).
- **Test 1:** PP-2026-0752 (internal). Results in SOP §9 and the order's 00-status. The WB guard worked; the coated-profile CMYK v01 is the wrong class for uncoated stock.

## 6 Oct: the process-colour engine took over the conversion step
- `claude/prepress/color/pp_cmyk.py` (PREPRESS-LAW §11) is now the conversion step for all process-colour art:
  - Curated CMYK snap for flat/brand colours;
  - **press-optimized** grade (the SOP's "Enhanced", now gamut-aware and config-driven);
  - **faithful** mode = SOP v0 Faithful.
- Fine-art photo reproduction still follows SOP v0: Faithful default, WB guard, Enhanced only on request. Use `pp_cmyk.py raster --mode faithful`, or `prep_v0.py` for the WB and levels steps.
- Status of the engine: `claude/prepress/color/00-status.md`.

## Pending
- Orders Autopilot: rebuild 0752 CMYK as v02 (Faithful → CRPC3, or the vendor's preference). Inbox note sent.
- Golden set: pull 30–50 past art/photo jobs, run the harness, Aurora/Tom grade, calibrate the (cal) gates. Now shared with the colour engine's golden set.
- Austin decides: a paid "Enhanced" + test-strip service, and one ganged physical test sheet (IDEAS-INBOX rows, 5 Oct).
- Vendor matrix: profile wanted, knockout vs overprint for metallics, metallic min line/gap, RGB vs CMYK.

## Next step
Golden-set run, then move the pipeline server-side (prepress service the Lovable edge functions call) so every art upload gets the metrics + three-up without tokens.
