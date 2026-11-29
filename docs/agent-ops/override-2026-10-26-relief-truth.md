# Override 2026-10-26 ~10:00 UTC (Austin, Cowork): relief truth. Nothing protrudes off a card; emboss is subtle; foil is flat

Fold into `standing-overrides.md` (top) on the next board run. Applies to every render prompt and every image we send or publish: Studio (Curator, V1, V3), quote renders (Higgsfield / NB Pro / render.nbp), case studies, inspiration, social.

> "These are not realistic. Anytime there are super 3D objects protruding off of the card, that's a big no-no … We can have embossing and debossing, and in some cases we can have multi-level embossing, but it's pretty subtle compared to this. It doesn't look that dramatic, and it wouldn't look like it's made out of metal like that." / "The layouts and the typography still look fairly generic to me on a lot of the concepts."

## Rules
1. **Nothing protrudes off the piece as a 3D object.** Pictorial elements (fruit, animals, crests, nuggets, jewels, figures) are flat graphics in the stated finish, never modelled objects. No cast metal, chrome bevels, liquid gold, gems.
2. **Heights:** flat hot foil = zero height, one flat metal tone, slight bite at most. Raised foil / raised UV = 0.05–0.2 mm, a thin glossy skin. Emboss / deboss = 0.3–1.0 mm and never taller than the card is thick. Multi-level (sculpted) emboss = still a gentle low relief in the paper, under 1 mm, never metal. Letterpress = shallow bite, pillowed rim. Metal cards = etch / engrave / colour-fill, no relief, no foil.
3. **A customer's "flat" / "no emboss" / "no 3D" is absolute** for every concept and every render.
4. **Prompt wording:** never describe a mark as sculpted, cast, 3D, carved, nugget, chunky, dimensional or "standing proud". Always state the relief line for the finishes present and "render only these finishes".
5. **Refines:** a previous render used as a reference is for layout and copy only; finish depth is redrawn per these rules, so a hallucination can't compound.
6. **QA before sending or publishing:** a render with a 3D protrusion, cast-metal look, relief taller than the card, slab edge / extra plies, foil QR, spec words on the piece, or a finish not in the spec fails. Re-render once with the failure named as a negative; if it fails again, don't send it or publish it.
7. **Creative floor (Studio):** concepts 2 and 3 each make one named layout move (off-axis grid, mark cropped off an edge, type as image, corner info block, rotated setting, extreme scale contrast, typographic system, front/back story); three concepts = three type classifications; a fully centred stack only when the customer asks; wreaths/crests only when the customer's own art has them.

Evidence: `claude/studio-v3/realism-audit-2026-10-26.md` (123 renders, 33% fail). Code: STUDIO-REALISM-1.
