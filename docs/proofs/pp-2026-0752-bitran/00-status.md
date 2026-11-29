# PP-2026-0752 · Daniel Bitran · 5 × 17×22 in art prints, CMYK + spot metallic gold · status

Paid 2026-10-03 01:00 UTC, $395 (quote QR-2026-1113, option 1). 120 lb textured uncoated cover (eggshell), 1 side, no lamination. Art: his flat JPEG of a thangka-style painting, 5967 × 7780 px (346 ppi at 17.236 × 22.236 in incl. 3 mm bleed).

## 2026-10-05 ~15:30 UTC: Aurora asked to double-check (Austin's instruction, Cowork)
- Internal note cmd 8ada6c32 → msg e373eb74, @Aurora only. She checks: (1) proof v1 print simulation vs his original (flat/dull?), (2) gold plate v01 vector vs her TIFF (fine scarf curves, medallions, crown; the ~90 crown specks dropped?), (3) anything she wouldn't send to press. Her fine-line hold acknowledged: production approval stays on hold until Francis has the vendor's metallic line/gap minimum.
- **Reply due Tue 6 Oct 12:00 Berlin (10:00 UTC)** as "0752 OK" or a fix list. Silent → Tom checks.

## 2026-10-05 ~16:00 UTC: image-prep test 1 (internal only, nothing to Daniel)
- SOP + numbers: `claude/prepress/image-prep/image-prep-sop-v0.md` §9. Compare sheet sent to Austin in chat.
- His photo is **hazy, not desaturated**: darkest 0.1% at L* 26 (true black ≈ 5). Auto-WB correctly skipped (estimators disagree by 10.9°: ochre ground is the painting, not a cast).
- **The v01 CMYK file is the wrong class**: FOGRA39 is a coated profile; on uncoated paper it prints flattest of all variants. **Replace it** with: Faithful prep (monochromatic levels, L-only sharpen) → **GRACoL 2013 Uncoated (CRPC3)**, relative colorimetric + BPC, from his original RGB. Or hand the vendor the RGB master if they'd rather RIP it. Check against proof v1's print simulation first; median edit ΔE 2.1, so no new proof unless it reads differently.
- Enhanced (extra LAB colour) is closest to his screen look but is an opt-in: only if Daniel asks for more punch.

## 2026-10-05 ~14:12 UTC: PROOF v1 SENT (Austin: "send it now, Aurora has her hands full")
- **Proof:** `proof.upload` cmd d79df31d → proof e47213de, message 912225e8. Review Desk item c7381b96 is due Oct 6 14:12.
- **Build:** the customer sheet was rebuilt from the internal one.
  - A (print simulation) and B (gold layer) were regenerated from **Aurora's revised mask** (posted 14:09 UTC, msg 0bc9d8c2). Her mask vs ours: IoU 0.989.
  - Specs are in plain words. The internal magenta crops were dropped, and so was the paper brand.
- **Pressman:** separate pass. Round 1 FAIL (craft/apology wording, paper brand, clouds unaddressed), fixed, round 2 PASS.
- **Message:** one question, "gold halo?". Default: no gold; the halo and clouds stay painted. It also tells him the gold reads as a satin glow on uncoated paper, not a mirror shine.
- **Ask closed:** 8ba6bc66 → done.
- **Not ours:** the orange speck at the bottom-left is in his own scan. Left as is.

## Print-ready draft set v01 (internal note cmd 95d51c36)
- `FRONT_2-METALLIC-GOLD-K100_v01.pdf` + `.svg`
  - Aurora's TIFF, vectorised with potrace. K100 only (C/M/Y verified empty).
  - IoU vs her raster 0.956.
  - Page = trim + 1/16 in bleed (17.126 × 22.127 in); Trim and Bleed boxes set.
- `README_v01.pdf`: specs plus the open items.
- `FRONT_1-CMYK_v01.pdf`: FOGRA39 (coated: the only profile available), TAC ≤ 300%. **Superseded in plan (see image-prep test above): rebuild for uncoated (CRPC3) before the vendor packet.**
  - Not on the order: over the upload limit (43 MB at 346 ppi; 23.5 MB at 300 ppi also refused).
  - A 300 ppi copy is in Austin's Cowork chat.
  - Preferred route: the vendor RIPs from Daniel's original sRGB file for uncoated.
- Profiles now available (ICC registry): GRACoL2013_CRPC6, GRACoL2013UNC_CRPC3, PSOuncoated_v3_FOGRA52.
- **Fine lines on Aurora's mask:**
  - Strokes: median 0.59 mm, p5 0.29 mm; ~3% under 0.15 mm.
  - Gaps: p5 0.29 mm; ~2.6% under 0.15 mm.

## Next
- **Aurora:** "0752 OK" or fixes by 6 Oct 10:00 UTC; else Tom.
- **Daniel:** approves, or replies "gold halo". If "gold halo", build v2 with the halo rays and bump the plates to v02.
- **12 h nudge:** ~02:12 UTC Oct 6.
- **Francis, before production:**
  - the vendor's minimum metallic line and gap on textured uncoated;
  - double hit for sheen?;
  - the metallic gold name/code (their standard, or PANTONE 871 U);
  - **knockout or overprint?** Proof v1 describes the gold as a layer "on top" of the painting. Most pressmen knock CMYK out under a solid metallic; ask the vendor which they want before the plates are final;
  - **colour:** do they want our RGB master (their RIP converts for the uncoated sheet) or CMYK in a named uncoated profile?
- **CMYK v02:** Faithful → CRPC3 (or the vendor's choice above), built with `claude/prepress/image-prep/prep_v0.py` logic at full resolution.
- **Wishlist:** an upload limit large enough for print PDFs, or an agent route to the private `production-files` bucket (same blocker as 0754).

## History
- 2026-10-05 run 59: the Aurora gate expired at 14:00 → Ask 8ba6bc66. Superseded the same hour by Austin's direct instruction.
- 2026-10-04 run 37: proof v1 + gold plate built (pixel classifier, 5 Pressman rounds) and posted internally for Aurora (cmd 37face5a, msg 1571935c). Files: `messages/order-d3a7af7a…/agent-17911214*`.
