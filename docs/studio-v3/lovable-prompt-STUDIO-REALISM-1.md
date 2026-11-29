# STUDIO-REALISM-1 · Curator renders: relief truth, a vision check before anything is shown or published, and braver type/layout

BUILD only, do not publish. One job. Run the full build and fix until it passes.

## Why (Austin, 26 Oct)
> "These are not realistic. Anytime there are super 3D objects protruding off of the card, that's a big no-no … We can have embossing and debossing, and in some cases multi-level embossing, but it's pretty subtle compared to this. It doesn't look that dramatic, and it wouldn't look like it's made out of metal like that." / "The layouts and the typography still look fairly generic to me on a lot of the concepts."

Trigger case: visualizer session `1e3e8047-f71d-4827-9d81-e3f71a75d40e` (brain `curator`, Black Oak Truffle Co.). The customer wrote "Flat metallic gold hot foil stamping for the central truffle cluster … (no 3D sculpted embossing die)". All three renders show cast-metal 3D truffles standing off the card, and one concept ("The Obsidian Ingot") put foil on etched steel. `final_copy` also carried the spec heading "Paper Stock & ThicknessMaterial" from the brief, and `word_check` passed it.

Audit of the last 10 days of public Curator renders on /inspiration (123 images, four independent vision reviewers against the production rulebook): **41 fail (33%), 68 minor, 14 clean.**
- Cast-metal / chrome / 3D objects standing off the piece: 16 (truffle brand ×7, plus chrome-bevel letters, a brass plaque inside a box, raised gold "inlay" on steel).
- Edges too thick, extra plies, fused stacks: 29. CALIPER-1 (17 Oct) has not stopped it on this path.
- Foil-stamped steel: 3. Gilded edges on rounded corners: 5.
- Foil or fake QR codes: 11. Spec words printed on the piece ("Paper Stock & ThicknessMaterial", "Cormorant Garamond", "Montserrat & Pinyon Script", "blind emboss underlay", "NEGATIVE RELIEF", "Mark only"): 7.
- Finishes added or dropped vs the spec (blind deboss rendered with ink + foil, letterpress metallic rendered as foil, silver spec rendered gold): about 30. Invented placeholder copy ("Ahmad", 555 numbers): 3.
- Creative: only 19 of 123 scored 4+/5. The rest are centred mark + name + contact, gold-on-black, wreaths and crests.

## Scope
The **Curator** render path only: the brain that writes `concepts[]` on `visualizer_sessions` where `brain='curator'` and renders `curator-<rank>-a1-*.jpg` into `ai-visualizer/sessions/<id>/`, plus its refine/redo path. Find it yourself; don't touch the V3/Studio Next (`sn_*`) engine, pricing, checkout, or the inspiration wall SQL function.

## 1. Relief truth in every Curator image prompt (code, not just the brain's words)
Today the brain writes `mockup_prompt` in prose and it reads like "raking lighting highlights the indentation and metallic reflection". The image model turns that into sculpture.
- Make sure every Curator image call appends the existing `buildDepthRealismBlock()` (`supabase/functions/_shared/depth-realism.ts`) with the concept's real stock pt, ply and finishes. If the Curator path already calls it, confirm and report where.
- Add a new spec-aware **RELIEF TRUTH** block (new `_shared/relief-truth.ts`, used by depth-realism so V1 gets it too). Build it from the concept's `recipe` + `finishes`, one line per finish present:
  - flat hot foil / foil stamp / metallic foil → "the foil is a flat metal film on the paper, zero height, a slight pressed bite at most; one flat metal tone, no shading or modelling inside it".
  - raised foil / raised UV / Scodix → "a thin glossy skin 0.05–0.2 mm proud (about the thickness of a sheet of paper) with a soft rounded shoulder; never a sculpture".
  - emboss / deboss / blind → "a soft low relief pressed into the paper, 0.3–1.0 mm and never taller than the card is thick; it reads by its grazing shadow, not by height".
  - multi-level / sculpted emboss → "still a gentle low relief in the paper itself, under 1 mm, soft edges, paper-coloured or foil-on-paper; never cast metal, never a freestanding object".
  - letterpress → "ink pressed into soft cotton, a shallow bite with a pillowed rim".
  - metal card → "etched, engraved or colour-filled steel; no relief, no foil stamping".
  - always: "Nothing on this piece protrudes off the surface as a 3D object. Pictorial elements (fruit, animals, crests, nuggets, jewels, figures) are flat graphics in the stated finish, never modelled objects."
- Add to the image NEGATIVE list: "3D object protruding from the card, cast metal, sculpted metal figure, bas-relief sculpture, repoussé, metal nugget, chrome bevel, liquid gold, jewel, gem, glowing type, foil gradient".
- **Customer "flat" is absolute.** When the brief or chips say flat / no emboss / no 3D / no sculpted die, drop every emboss/raised word from all three concepts' recipes and prompts, and add "completely flat, no relief anywhere" to the image call. Log `[prohibition-honoured]` / `[prohibition-violated]` like the other prohibitions.
- **Word scrub on `mockup_prompt` before the image call:** replace "sculpted", "sculptural mark", "3D", "dimensional", "carved", "cast", "nugget", "chunky", "standing proud", "embossed metal" when they describe a mark or motif with the flat wording for that finish. Keep "floating sculpturally" only as a staging phrase for the card itself.
- **Refine from a previous render:** when an earlier render is passed as a reference image, state "use this image for layout and copy only; ignore its finish depth and redraw every finish flat per RELIEF TRUTH". A hallucination must not compound across refines (the truffle session was a refine of earlier 3D renders).

## 2. Spec landmines enforced in code, not left to the brain
After the brain returns concepts and before rendering, run a deterministic fixer (reuse house-spec / rulebook predicates where they exist) and log each change to `render_diagnostics.spec_fixes`:
- metal stock + foil stamp → change to colour-fill / etch, and say so in the rationale.
- QR with foil, emboss, deboss or UV → flat ink.
- gilded / foil edges + rounded corners → square corners.
- emboss/deboss on soft-touch, laminate, plastic → drop the impression (or swap to raised UV on soft-touch).
- spot UV on cotton/uncoated → clear foil.
- raised foil colour other than gold, silver or holographic → nearest of those.
- QR: render a QR only when the customer gave a URL for it, generated as a real code and composited in flat dark ink on a light ground; otherwise no QR in the image. Never foil, silver, gold, embossed or "decorative" QR.
- Blind = no ink and no foil. Render only the finishes in the recipe: add the line "render only these finishes: <list>; nothing else is metallic" to every image call.
- Confirm CALIPER-1's edge line (`card-caliper.ts` / `edge-caliper-gate.ts`) is in the Curator image call too; 29 of 123 renders still showed slab edges or 4–5 plies.
- `final_copy`: drop any line that is a spec heading or spec words ("Paper Stock", "Thickness", "Material", "Dimensions", "Orientation", "Corner Finish", "Quantity", "Edge Finishing", "Foil Stamping", PMS/CMYK values, pt weights). `word_check` treats those as stray words, not found words.

## 3. Vision check before a render is shown or published
Add a cheap post-render check on every Curator image (our own key, `ai_routes` image/other route; Gemini Flash-class or Claude Haiku 4.5 vision, whichever is cheaper per image on our keys). Input: the image + the concept's stock, ply, finishes and the customer's prohibitions. Output JSON:
`{"pass": bool, "issues": [{"tag": "3d_protrusion|relief_too_tall|metal_sculpt|foil_gradient|thick_edge|extra_layers|fused_stack|impossible_combo|spec_mismatch|garbled_text|spec_words_printed|fake_qr"}], "note": "..."}`
- Fail on: `3d_protrusion`, `metal_sculpt`, `relief_too_tall`, `thick_edge`, `extra_layers`, `fused_stack`, `spec_words_printed`, `impossible_combo`, `fake_qr`. Add `fake_qr` and `finish_added` (a metallic or ink finish not in the recipe) to the tag list.
- Cost: about 16 Curator renders a day today. A Flash/Haiku-class vision check is well under $0.01 each (≈ $0.05/day); rerolls at ~$0.13 each on maybe a third of renders ≈ $0.70/day. Cap rerolls at 40/day; past the cap, flag instead of reroll.
- On fail: **one** reroll with the failed tags restated as hard negatives ("the previous attempt showed X; this time Y"). On a second fail: keep the better image for the customer (never a dead end), mark the concept `realism_flag=true`, and **do not publish it to `inspiration_cards`** (create the card with `is_public=false`, or skip it, whichever matches how the sync works today).
- Write every check to a small table `studio_render_checks` (session_id, rank, attempt, model, pass, issues jsonb, cost_usd, created_at) so we can measure the fail rate weekly.
- Budget guard: respect the existing Studio daily budget/breaker; if the check times out (>12 s) the render passes through and the row logs `timed_out`.
- **Backfill (admin-only, dry run first):** an admin RPC `studio_realism_backfill(p_days int, p_dry_run bool)` that runs the same check over public `inspiration_cards` from the last N days (source `v1` with curator images) and, when not a dry run, sets `is_hidden=true` on fails. Do not run it live; report the dry-run counts for 10 days.

### 3b. Take the 41 audited failures off the public wall now (reversible)
In the same migration, `update inspiration_cards set is_hidden = true where id in (...)` for these 41 ids (audit 26 Oct, reasons in `claude/studio-v3/realism-audit-2026-10-26.md`). Nothing is deleted; detail pages 404/redirect the same way other hidden cards do. Report the row count.
'9c711881-ea73-473f-856f-a945a0a99938','0aff0550-88ba-49cb-ba9d-bd694d0f1d2a','05e615c6-8440-45af-83ea-1c25e5fc3a10','6a5e1d10-728e-40ba-86a3-5d2f14c4860a','d5303592-e156-400a-998f-2cc07280dc27','607ac9f8-ddf2-4f34-9d60-254a2b5abe34','d2a38cf6-0afb-4616-b321-094394459479','2a3b88d0-b3c6-4d46-91a6-85c875f37e5a','a85025d9-d717-4691-8d47-d0578ff9734f','8975d266-cb05-4883-8c4b-6716f0a10f1c','b96177e0-5354-457a-9752-7f968e2ba7a3','c15fece3-f6d3-460a-8d71-1e9601914869','49553d5e-6886-4d51-8df6-60431c9e647a','18739a02-4598-4464-aeae-63b3ab24da35','747b0930-6402-4e7b-a22d-14b553fa9409','a4890710-093c-4586-a352-27e4f2409c96','a1fdb728-e771-4833-b6da-4e9d256facfb','810a12d5-3262-406c-9680-b4f58b7acb4c','72592218-5158-4fb7-87c0-303c158069c1','226ef453-32ba-4dec-ba27-21c60a91bb9d','45ff1b25-cd73-455f-a8ca-9a47a4e9a33d','ca25e617-d1fa-4cd1-ae18-1c4147322ebe','c84985be-2cb9-4510-9991-9bcecbd0f741','864af78f-4a43-4aeb-a4d4-c8582767bc39','c369e8e3-95e3-49ab-970a-8e1ee6b21912','b7651945-2d72-4caf-868c-5e81eb6f4145','15f0d8a7-074c-4e9c-b88a-414414e2696a','06276fc4-1582-4412-8937-c9000da4289b','30ccb00f-4a48-4118-95e5-4b07ab30f004','7444722c-b261-4804-a5ac-c4ba5a307a01','357b5833-efde-4d80-a6e2-39191f33c078','0f3caa24-670f-443b-a3fb-eb82a282bde8','3dab579f-0408-4c67-ac32-70fccb7e9e29','a4acc8fc-434b-4dc0-b36f-89ba94680dc7','b0213452-3938-400e-8a92-baacae06d595','00916acb-6d5c-4259-98a4-7c2601b5f9cf','74d615cb-0adc-4af2-bb05-d1b8d126a701','d363bbf6-851e-4cdd-b830-21b6231d3fcc','7396606b-fc8b-4011-aada-e7063b149929','9a846d74-5b00-40db-849e-a4f7a806a2f2','24a4c16f-107c-4d86-8601-0751d396373a'

## 4. Braver typography and layout (Curator brain)
Evidence (last 5 days of Curator concepts): almost every `composition` is "mark centred and dominant, name small and centred below, contact centred", and all three concepts in a session share a type direction ("a classical serif with moderate contrast, set small and slightly tracked wide"), which breaks the recipe's own "must not share a type character" rule.
- Update the `curator_recipe` row in `studio_tuning_overrides` with a migration (backup the current value to `curator_recipe_backup_20261026` first; bump `version` to `2.2-relief-type`):
  - append the RELIEF TRUTH law and the customer-flat law to `landmines` (wording in section 1);
  - append to every `shots[].prompt`: "relief truth: foil lies flat, emboss under 1 mm, nothing stands off the card as a 3D object";
  - append the **LAYOUT + TYPE** block below to `recipe`.
- Validate the brain output in code: if two concepts share the same type classification or the same layout move, or concepts 2–3 use a fully centred stack, re-ask the brain once with the violation named (cheap, text only).
- Switch the Curator brain model to `claude-sonnet-4-6` with `claude-haiku-4-5` as fallback (`studio_curator.model` / `fallback_model`). The 13 Oct bake-off had both at 6/6 valid; Sonnet costs about $0.019 per run vs $0.001, roughly +$3/month at today's volume (≈5–6 Curator sessions a day). Keep the 30 s brain timeout; if p90 goes over 40 s, report it.

**LAYOUT + TYPE block (paste into `recipe`):**
> Layout and type are where a concept earns its price. Concept 1 may keep the customer's stated layout exactly (their words win). Concepts 2 and 3 must each make one named layout move, written first in `composition`, and no two concepts use the same move: off-axis asymmetric grid with a hard left or right margin · the mark cropped large so it bleeds off one edge · type as the image (a monumental initial, numeral or word at 60–90% of the card) · all information in one corner block, the rest silence · vertical or rotated setting along the long edge · extreme scale contrast (one element huge, everything else at 6–7 pt) · a typographic system (mono columns, rules, a spec-sheet grid) · front and back telling one story across the turn (mark front, everything else back). A fully centred stack (mark, name, contact all centred) is allowed only in concept 1 and only when the customer asked for it.
> Type direction names: the classification (didone, grotesk, slab, flared, monospace, blackletter, script…), two specific traits (e.g. ink traps, squared counters, ball terminals, a tall x-height), the case and tracking, the size relationship, and the pairing. At most two families per concept; the three concepts use three different classifications. Never default to "a classical serif set small and tracked wide" or "a clean geometric sans": those are the generic fallback the customer can get anywhere.
> Wreaths, crests, laurel frames and ornamental borders are used only when the customer's own art has them.

## Tests
- Unit: RELIEF TRUTH builder returns the right lines for flat foil, raised foil, emboss, sculpted emboss, letterpress and metal; "flat" prohibition strips emboss words; mockup word scrub; spec fixer cases (metal+foil, QR+foil, edge foil+rounded, spot UV+cotton); `final_copy` spec-word filter drops "Paper Stock & ThicknessMaterial".
- Integration (test session, `is_test_run=true`): rerun the Black Oak brief from session `1e3e8047…` and attach the three new renders + their `studio_render_checks` rows to your reply. Expected: flat foil truffles, no metal sculpture, three different type classifications, concepts 2–3 not centred.
- Backfill RPC dry run for 10 days: report how many cards would be hidden, by issue tag.

## Report back
Files touched, where the Curator image call lives, whether depth-realism was already wired in, the migration number, the test renders, the dry-run counts, credits used. Then stop. Do not publish.
