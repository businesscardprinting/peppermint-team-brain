# House standard: separations, ink files and mask files (Austin, 2026-10-05)

> **SUPERSEDED in part by `claude/prepress/PREPRESS-LAW.md` (v1, 2026-10-05).** Where they differ, the law wins: house bleed is now **1/16 in**, spot-ink plates are K100 with the PMS in the file name, the naming vocabulary is new, and the proof adds a Production Key page.

**Applies to every order.** Owners: the Prepress Desk, the print-ready file / Plate Room agents and the Pressman. It beats older text in `playbook-v0.md` §4 and §7, `prepress-desk-charter.md`, the art-director skill and older build scripts wherever they disagree.

> "Inks, either spot colour or 4-colour process, get their own files, and each finish gets its own file. We call those mask files. They are black and white, where black has the value K=100%. Where black is, the finish appears (for example foil), and where it's white, it gets nothing. We need to show these separations in the proof as well, so things are clear to the customer and to the producer/vendor or pressman who runs it that day." (Austin)

## 1. The file set (one file per plate per side)
| Plate | One file per… | Contents |
|---|---|---|
| **Ink: CMYK process** | side | The process-colour art only, in DeviceCMYK. House rich black = **C60 M40 Y40 K100**. Small type and hairlines stay K100 only. |
| **Ink: spot (Pantone)** | spot colour, per side | That ink alone, as a named spot swatch at 100%. |
| **Finish mask** (foil, raised foil, spot UV, raised UV, emboss, deboss, letterpress, white…) | finish (and foil colour), per side | **Black and white only. Black = K 100% = where the finish goes. White = nothing.** Vector, no greys, no tints. |

- Every plate of an order has **the same page**: trim + 3 mm bleed, art in exactly the same position. Overlaying any two plates must register perfectly.
- No marks, no die line and no live text on plates. The die/cut line is its own file when the job has one (`die_cut_line`). A plain rectangle card has no die file.
- **Naming:** `<ORDER>_<SIDE>_<seq>-<PLATE>.pdf`, with seq in press order (ink 1 → white/letterpress 2 → foil 3 → emboss/deboss 4 → UV 5). Examples: `PP-2026-0759_FRONT_1-INK-CMYK.pdf`, `PP-2026-0759_FRONT_2-FOIL-SILVER-RAISED-MASK-K100.pdf`.
- **Formats:** an SVG for viewing and editing, and a PDF as the print file. SVG can't carry CMYK, so the **PDF is the file the vendor prints from**: true DeviceCMYK (ink builds, and 0/0/0/100 for masks), TrimBox and BleedBox set, no RGB, no fonts. Austin said SVGs are fine to share; send both, and point the vendor at the PDF.
- `production_files.category` mapping is unchanged from playbook §7 (`cmyk_front`, `foil_mask_front`, `spot_uv_mask_back`, …).

## 2. The proof shows the separations
Every proof that has more than plain CMYK carries a **"Print separations: what prints where"** section. For each side it shows, in a row:
1. **Composite** (what you hold)
2. **Each ink plate** (labelled with its build, e.g. "Rich black C60 M40 Y40 K100" or "PANTONE 433 U")
3. **Each finish mask** (black on white, labelled "Black = foil · white = nothing")

Each tile shows the dashed trim line and the plate's file name. The spec box lists every ink (existing rule: every Pantone and the CMYK build) and every finish. This is so the customer, the vendor and the pressman on the day all read the job the same way.

## 3. How to build it
- Build **one layered master per side** (our build scripts already do this): `PRINT-*` / `INK-*` layers for inks with `data-plate="ink" data-cmyk="C,M,Y,K"`, one layer per finish (`FOIL-*`, `UV-*`, `EMBOSS-*` …) with `data-plate="mask"`, and a non-printing `CUT` layer.
- Export the plates with **`claude/prepress/pp_plates.py`** → `export_side(master, order, side)`. It writes the SVG and the CMYK PDF for every plate, strips RGB defaults and unused fonts, and sets TrimBox/BleedBox.
- The proof's separation tiles are rendered **from those exported plate files**, never redrawn, so the proof and the plates can't drift apart.

## 4. Pressman checks (added to every proof and package check)
- The plate set is complete: one ink file per ink set per side, one mask per finish per side, and nothing extra.
- Ink PDFs hold only their declared CMYK/spot values. Mask PDFs hold only 0/0/0/100. No RGB, images, fonts, text or strays. Boxes are identical across plates.
- Each mask overlays its master layer and the proof composite exactly (render both, 0 shift).
- The proof's separations section matches the files and states every ink and finish.

## 5. Timing
- The layered master and the plate previews are built **for the proof**, because the proof now shows them.
- The **final plate set is re-exported from the approved master** at approval (playbook §7), and that set is what goes to the vendor.

## 6. First job under this standard
PP-2026-0759 Restockbox, proof v2 (2026-10-05). Four files: FRONT and BACK `1-INK-CMYK` (rich-black flood) and FRONT and BACK `2-FOIL-SILVER-RAISED-MASK-K100`. Build record: `claude/proofs/pp-2026-0759-restockbox/build-v1-engine.md`.

## Open for Austin (not blocking)
- **Foil running over ink:** the 0759 black flood runs solid under the raised foil (no knockout), because raised digital foil sits on top of the laminated print. Hot foil on bare stock would need a knockout plus a 0.3 mm trap. Confirm this as the house default per process.
- **PDF/X:** the plates are plain PDF 1.4 with no OutputIntent. Some trade printers ask for PDF/X-1a or X-4. Add a preflight step when a tool is available.
