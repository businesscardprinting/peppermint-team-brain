# Standing override, 2026-10-06 ~01:50 Berlin (rev 2 ~02:55): look at everything they send; build to their art; pick the substrate from the art

Austin, Cowork, on TY Walker @ Braveheart Entertainment, QR-2026-1298.
- First, on why we didn't follow their art: "maybe we owe them … production specs that DO NOT alter their… finished design".
- Later: "If they're taking the time to attach stuff or send us stuff, we need to download it and look at it, or if it's a PDF, render it, rasterize it, scan it, and look at it… like a human would."

This is waiting to be merged into `standing-overrides.md`. Until then it ranks with that file's top blocks, together with `override-2026-10-06-art-read.md` (Art Read lanes). Case study: `claude/estimating-dept/case-studies/QR-2026-1298-braveheart.md`.

## What went wrong
- **Email 1** carried no files; TY said print-ready files would follow. The agent guessed a build (a white cotton front ply) and rendered from the dragonfly on his website.
- **Email 2**, 50 minutes later, carried the full proof sheet and print package: 4 names, black front and back, a photographic dragonfly, gradients, white small type, a blue script. The files came in as bare storage paths, so the agent never opened them, and it replied "How many names are we doing?", a question the art answered.
- The group price (4 names for $1,820) went out only in the email text. The checkout still offered 1 name.
- After Austin looked: uncoated or cotton board was the wrong substrate for this art anyway. Deep blacks, gradients and photography want a laminated or coated sheet.

## Rules
1. **Every new file on every customer message gets opened, the same run, like a human would.** Images are viewed, PDFs/AI/EPS rasterized and viewed page by page, ZIPs unpacked and every entry viewed. That holds on the first message and on every reply after it; replies are where the finished art usually arrives.
   - If a file can't be opened: stop, and don't send anything the file might contradict. Fetch it another way (storage via signed URL, info@ Gmail, admin as Austin). If that fails, post a hold plus an Ask, and send at most a one-line "got your files, back to you shortly".
   - FILEPREV-1 (sent 2026-10-06) makes previews automatic for humans and agents. JOURNAL-1's guard blocks a customer send while customer files are unopened.
2. **Finished art sets the build** (Art Read Lane 1). The spec reproduces it as designed: colours, stock colour, imagery, every element. Never change their art to fit a guessed stock.
3. **Pick the substrate from the art's character, not from the customer's wish list alone.**
   - Deep blacks, big dark floods, gradients or photographic imagery → coated/laminated: soft-touch matte, silk matte, or gloss laminate / UV-coated. Foil sits beautifully on top.
   - Uncoated or cotton is for type-led, flat-colour, impression-led designs (letterpress, deboss, foil on texture). On cotton, floods mottle and photos go flat.
   - When the customer asked for cotton (or "thickest uncoated") but the art is dark/photographic, recommend the laminated build and keep their stock as an honest alternative with the trade-off in one line.
4. **Edges as part of the look.** Dark cards: offer painted black edges in the base build when the core is white, so the card reads solid. On premium multi-name jobs, offer foil edges matched to the main foil as a "+$X" upgrade.
5. **Group pricing goes into the checkout,** not just the email. When a multi-name price is quoted, write it to `options` in the same run ("Quantity shown is per name").
6. **Corrected spec → corrected vendor RFQ** in the same run, and supersede the old VQR.
7. **Don't flood the customer.** When several corrections pile up, consolidate them into one message. After three outbound emails without a reply, no more until they reply, book, or the follow-up cadence says so.

## Worked example (QR-2026-1298)
- **v2, 23:52 UTC:** smooth black-core, 4 names; still no render.
- **Render add-on, 00:37 UTC:** sent by the autopilot.
- **v3, 00:55 UTC** (msg 787cf530; command 6c73169a):
  - The build: 32pt soft-touch laminated, purple foil names, white foil BRAVEHEART with knockouts, black painted edges.
  - Price, 4 names: 100 $795 / 250 $1,195 / 500 $1,595 / 1,000 $2,395. Lavender edge-foil upgrade +$195 at 250 each.
  - Renders built from his own files: the proof sheet was cropped, the contact lines placeholdered, and NB Pro did a material-only pass per side with the card filling the frame. Every word was QA'd. Then the two faces were composited into the hero scene.
