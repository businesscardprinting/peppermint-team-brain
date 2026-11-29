# Peppermint Studio taste loop: rubric and protocol

Started 3 Oct 2026 on Austin's ask ("set some agents on a self-improving loop"). The Studio is live on gus (`studio_brain` = gus since 2 Oct 21:44 UTC). This loop is about **output quality**. The separate "Peppermint Studio live watch" task covers health (errors, spend).

## Each run
1. **Collect.** Read-only SQL on the Lovable project `29d6005c-819c-4a6e-8805-422ccd239572`. Take every Studio session since the last run (real and test), with:
   - concept name, family, brief text;
   - `plate.design_score` (once prompt 14 lands);
   - render statuses and fallbacks;
   - signed image URLs from `render.final` / `render.fallback` payloads (regex `https://[^"]+/sign/studio-next/[^"]+`). They're valid for 7 days.
   - the plate image `plates/.../front-render_face.png` and the back.
2. **Look.** Download the images and make one contact sheet per session (flat front, flat back, photos). Judge them by eye.
3. **Score** each session 1–5 on each axis:
   - **Wow:** would it make someone pay $1,000+? Polished, moody, studio product shot.
   - **Design:** hierarchy, use of space, typography with character, no sparse corner text.
   - **Truth:** every word is right; no misheard or invented words; nothing unconfirmed printed.
   - **House look:** dark stone or slate set, moody light; no velvet, ribbons or light rooms.
   - **Both sides:** the hero shows the front and the back, both readable; the flat proof is available.
   - **Brief fit:** the customer's idea, names, date and venue are on the piece; the hero is the right hero.
   - **Flow:** time to first look, no dead ends, the refine got a photo.
4. **Write** `claude/studio-v3/taste-loop/scorecard-YYYY-MM-DD-HHMM.md`:
   - a table of sessions × axes;
   - the 3 worst moments, with evidence (session id, event, image name);
   - trend against the last scorecard.
5. **Fix.** When the same failure appears in **2 or more sessions**, or once in a real customer session with clear evidence:
   - read `claude/command-center/ACTIVE-BOARD.md`;
   - check that Lovable isn't already working on it (`list_messages`);
   - send **one** focused Lovable prompt (BUILD, no publish, test cap ≤ $15, prove-it runs);
   - log it in `claude/command-center/lovable-send-log-2026-10-01.md` (read the project copy, append, write the full file).
   - **At most 1 fix prompt per run.**
6. **Report** to Austin with SendUserMessage, 5 lines at most: the average score, the best and worst session, what was sent. Stay quiet if nothing changed and no sessions ran.
7. **Active testing,** once prompt 15's test door is live: run 2 fixed briefs per run on the live `/studio?k=<preview key>` with headless Playwright from the cloud container. Rotate through:
   - Austin's rock-and-roll wedding voice brief;
   - a business card with a logo;
   - a gift box with gold foil;
   - hang tags;
   - letterpress stationery.

   Answer "You decide" on the cards, wait for `data-state=photo|fallback`, screenshot, then fetch the test summary. **Cap: $6 per run.**

## Hard rules
- **No publish.** Never change `studio_brain`. Never message customers. Never touch prices.
- **Read-only DB.**
- **Real customer sessions:** never share their contents outside the project docs.

## Austin's grades: the reward signal (added 3 Oct)
- **The Taste Bench artifact** (https://claude.ai/artifact/Xoxkto5VB63NzdnX9vbyFq) holds 213 past sessions: 176 old v1 and 37 gus. Austin scores each one 1–5, with tags and a note.
- **Each run:** read the `grades` collection (`ArtifactData list`, url above). Then:
  - compare your scores with his on the sessions he graded, and report the agreement;
  - recalibrate toward his taste;
  - collect his 5s and his "would buy" / "great type" tags as **exemplars**, and his 1–2s plus their tags as **anti-patterns**.
- **When there are ≥15 new grades:** write a short "what Austin rewards" note to `claude/studio-v3/taste-loop/austin-taste-notes.md`. Propose changes to `sn_config.taste_constitution` in the scorecard; Lovable applies them only after Austin OKs them.
- **Taste constitution v1:** `claude/studio-v3/taste-constitution-v1.md`.
