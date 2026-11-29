# Override 3 Nov 2026 (Austin, Cowork, on PP-2026-0882 Donald @ Kenosis Holdings)

**Austin:** "There needs to be always a 2D flat front-and-back proof of both objects, the envelope and the note card, as well as a render. Often, the render is going to lie or go sideways in ways that the 2D proof will not." And: "we need to make sure that we list and show mask files like we used to do, like black and white, and show them what's going to be the matte gold foil 171M."

## Rules (every customer proof, every lane: Orders Autopilot, Prepress Desk, Cowork, designers)
1. **The 2D flat is the proof.** Every piece in the order gets a flat, to-scale view of its front AND back (back shown even when blank: "blank for writing"). Multi-piece sets (card + envelope) show every piece. Envelopes show front, back with flap closed, and inside with flap open when anything prints inside (liner, foil).
2. **Plate (mask) pages.** One black-and-white tile per pass: black = where that ink/foil/liner goes, white = bare stock, dashed trim. Label each with process + colour code (e.g. "Hot foil · matte gold 171M", "Letterpress · PANTONE 7546 U"). Edges get their own tile when foiled/painted.
3. **Renders are previews, never the proof.** Photos go on their own page labelled as previews ("go by the Pantone numbers"). A render that contradicts the flats (wrong rule order, missing edge foil, redrawn logo, impossible construction) is not sent. Fix by fitting the exact flat art into the scene, or regenerate.
4. **Spec text is copied from the locked spec**, never retyped. No "PMS 171M" (171M is a foil code), no point thickness on envelopes, no "no deboss" on letterpress.
5. Customer-facing proof PDF is raster only (300 dpi pages, no fonts, no vectors); vector plates and SVG masters stay internal on the order (review files only, never in `file_paths`).

## Round-2 verdicts (Austin, 3 Nov, reviewing 0882 proof v2)
6. **Edge foil / edge paint is never drawn as a border on the face.** It cannot be seen from the front or back. Show it as an edge profile (tilted, magnified corner with the foiled sides) and give flats a soft drop shadow so they read as objects. Same for envelope flaps: a flap shadow, not an outline.
7. **Logos are the customer's logo, not a redraw.** If the source is low-res, AI-upscale first, then trace; check the trace against the source (overlap/IoU) before it goes on a proof. Small balancing is OK; reshaping is not.
8. **Rules and borders need an intentional relationship to the edge.** Pick a spacing system (e.g. edge→gold = gold→navy) and show it; lines either bleed off a fold or stop with clear breathing room. Nothing that looks accidental.
9. **Corner logic is consistent.** Rounded flap → every rule on it rounds concentrically at the point; pointed flap → all pointed. Same in the 2D flats and the renders.
10. **No horizontal band or line across an envelope fold** (inside or out) unless the customer asked for it.
11. **Letterpress/deboss must be shown pressed in** (a macro preview of ink in the impression), using the exact art, never an AI-invented mark. Foiled edges must show on the edge profile in renders, not as a fat face border.
12. **When unsure, show 2–3 variations** to Austin on an internal options sheet with a pick, then build the proof on the pick.
13. **Inside-flap foil and liners stay clear of the gum band** (assume 8 mm until the die-line says otherwise).

## Round-3 verdicts (Austin, 3 Nov, reviewing 0882 proof v3)
14. **Trace from the customer's best file.** Before any trace, list every file the customer sent across the quote, Studio uploads and the order (Studio uploads live in `customer-files/logos/…`; the quote's ART READ names the best one). v1–v3 of 0882 were traced from small emailed images while a 5001 px Studio JPEG sat unused; the trace lost the KENOSIS/HOLDINGS hairline and thickened the serifs. Upscale to 4K first (NB Pro, `pp_upscale.py`), then trace (Recraft when reachable, else potrace), then check IoU and edge error against the source per region; trace from the source itself where the 4K redraw drifts.
15. **Envelope flap rules run straight into the fold.** Austin prefers that to rules that stop short.
16. **Taste calls can go to the customer as options.** When Austin says "let the client choose", the proof shows labelled versions (A/B/C, 1/2/3) side by side and asks for one reply with the picks; plates are made for every option and finalised after the pick.
17. **Draw foil so it reads as foil.** Gold in flats gets a metallic sheen (not flat ochre), plus a key chip "Matte gold foil 171M · real stamped foil".
18. **Edge profiles at true thickness.** 32pt = 0.76 mm; magnify the corner, never the thickness alone.
19. **If a render can't be both realistic and exact, send the 2D proof only.** Photos must match the version being shown; drop photos made for a superseded design. Letterpress macros: exact-art deboss composite on an AI blank-paper plate, then an NB Pro material-only edit with real letterpress references; check the mark outline against the exact mask before use. Austin's reference look: deep impression, bright rim on the near wall, soft shadow on the far wall, ink sitting in the floor, fine cotton tooth.

Worked example: PP-2026-0882 proof v4 (agent_commands `bdc8845f`, 3 Nov; supersedes v3 `9b9aeead`, v2 `4c16a1a2`), status `claude/orders/pp-2026-0882-kenosis/00-status.md`.
