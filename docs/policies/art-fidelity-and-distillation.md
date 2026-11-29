# Art Fidelity & Distillation: how we redraw a customer's art for print

**Canonical policy · 2026-10-08 · Owner: Austin.** Applies to every agent and human who redraws, vectorizes, simplifies or plates customer art: Plate Room / vector engine, Orders Autopilot / Prepress Desk, Pressman, Estimating (Art Read, Lane 3–4 concepts), Studio, Tom, Aurora, Bailey.
**Beats:** review-desk policy §2 "micro-detail… simplify it", the art-director skill §5–6 "fewer, bolder parts", Quote playbook v2.6 §H.5 "simplify, minimalist, one stroke weight" (now only for designs we create from scratch), and any 0.6 mm-driven redraw habit. Numbers come from **House Spec v2** (`claude/house-spec/house-spec-v1.md`, top block).

## Why this exists
PP-2026-0726 (Chad Montgomery, "From the office of" note cards, antique gold foil). His AI mockup had a breaking wave with spray strands about 0.3 mm wide. Because our house rule said foil needed 0.6 mm, the engine redrew the wave as a bold blob with one curl. It kept the AI's decorative diagonal "speed" lines and doubled hash rules. The customer approved a 2D proof that called this "a little bolder". Tom caught it. He has flagged the same loss of character on 0745, 0749, 0769, 0504 and 0773. Our partner says foil and letterpress hold **0.1 mm** and strike best at **0.15 mm+**, so Chad's strands would have printed as drawn. We simplified something the press could hold, and we kept the noise.

## 1. The law
**Change only what the press can't hold, or what is clearly noise. Keep everything that makes it theirs.**
A redraw is a restoration, not a reinterpretation. The customer must recognise their mark instantly, at arm's length and at 400%.

## 2. The redraw procedure (every mark, every time)
1. **Character note first (3 lines, in the Pressman report).** Name:
   - the **Signature**: the 1–2 elements that carry the personality (Chad: the wave, its curl and its spray);
   - the **Structure**: name, hierarchy, frame logic (Chad: arched badge, banner, marquee frame);
   - the **Noise candidates** (§3).
2. **Measure against House Spec v2.** Lines: target 0.15 mm, floor 0.1 mm. Gaps inside foil: target 0.25 mm, floor 0.15 mm. Raised foil / raised UV: target 0.3 mm, floor 0.17 mm. **Only elements below a floor are candidates for change.** Everything at or above the floor is drawn as the source draws it.
3. **Smallest fix wins.** Climb this ladder only as far as needed:
   1. keep as is;
   2. thicken locally to the target, keeping the shape (a stroke to 0.15 mm, a gap opened to 0.25 mm);
   3. merge or drop individual specks that are both below the floor and too small to read (e.g. spray dots under ~0.2 mm), keeping the silhouette and roughly the same count;
   4. move the detail to another process (ink instead of foil);
   5. **redesign: only as "Our take", never in the plates, without the customer's yes.**
4. **Signature elements are traced and registered on the source, not reimagined from a prompt.** A Nano Banana / Recraft clean-up prompt for a customer mark says: "faithful clean-up, keep every stroke, curl, spray strand and their count, only clean the edges and make lines solid". It **never** says "simplify", "minimal", "one stroke weight", "bolder" or "timeless" for a signature element. Then per-element registration on the source and the true-up kit (`claude/vector-engine/trueup-kit-v1.md`), as in override 2026-10-07.
5. **Fidelity check (Pressman).** Overlay source and redraw at the same scale, signature element first:
   - **Silent OK:** silhouette IoU ≥ 0.90 and no more than ~15% of sub-elements lost. Proceed.
   - **Visible change:** IoU 0.80–0.90, or a noticeable count or character drop. An "Your art / What prints" side-by-side panel on proof v1 is **mandatory** (hard fail without it), plus one honest line per change.
   - **Redesign:** IoU < 0.80, or the Signature reads as a different drawing. Not allowed in the plates. Rebuild faithfully; a redesign may only appear as "Our take".
   - Until the IoU script is wired into the Plate Room, do it by eye at 100% and 400%, and record "fidelity: silent / visible / redesign" plus the reason in the Pressman report.

## 3. Distillation: cutting AI noise (on the customer's behalf, with their yes)
AI image tools add things a designer wouldn't draw on purpose: extra divider rules, doubled frames, hash or dot rules repeated three times, ornaments and fleurons repeated everywhere, meaningless diagonal "speed" lines, random sparkles and stars, faux bevels, gradients and textures, frames inside frames, pseudo-letters.
- **The test, per element:** does it carry meaning, structure or the customer's personality? Would a skilled designer have drawn it on purpose? If not, it's a noise candidate.
- **Never silently delete.** Noise cuts live in **"Our take"** next to **"As you sent it"** on proof v1 (Team V2 item 3). For AI-generated art, "Our take" is usually our pick, with one plain reason ("we took out the two diagonal lines at the top; the badge reads stronger without them").
- **Keep the Signature, the name and the frame's logic.** Distil around them, never through them. Cutting the wave to save the diagonals is backwards.
- **Finished, designer-made art (Art Read Lane 1):** no distillation offered unless they ask.
- **Chad, worked example:** Noise candidates are the two diagonal lines at the upper left and right, and the doubled hash rules. Signature is the wave. Structure is the badge, banner and marquee frame. "As you sent it" keeps the full wave and the diagonals; "Our take" keeps the full wave and drops the diagonals, with the hash rules reduced to one clean pair.

## 4. The four-judge pass (every proof v1 with art we touched)
Before posting, look at each version through four people and write one line per judge in the Pressman report:
1. **The grumpy pressman** (35 years in an offset shop): will it strike clean, hold registration and not fill in? Is there anything fussy he'd have to fix?
2. **The 26-year-old Etsy/Pinterest stationery designer:** did we keep the charm? Would she pin it?
3. **The snooty New York art director** (Pentagram-level): restraint, hierarchy, type, one clear idea, no decoration for its own sake.
4. **The customer** (real estate agent, office manager, landscaper): do they recognise their idea, and does it feel better rather than different? Would they show it off?
- **When the judges disagree:** the press is non-negotiable (but under v2 it rarely objects). In "As you sent it" the customer's recognition wins. In "Our take" the art director and the designer lead. A version that fails judge 4 never goes into the plates without their yes.
- Format: `judges: press ✓ 0.15 holds · charm ✓ wave kept · AD ~ diagonals are noise → Our take · client ✓ same mark`.

## 5. Meeting them halfway
Customers who bring AI art often iterated for hours and are attached to it. That's fine. Our job is to show them the better version with confidence and warmth, never to correct them.
- **Two versions for AI art:** A "Yours, made print-ready" (faithful) and B "Our take" (distilled). Recommend one with one reason. Compliment the idea, never the tool; never call it "AI art" in a way that judges it.
- **One push only.** If they choose A, print A beautifully and don't raise it again.
- **Halfway moves that usually land:** keep their signature and cut the noise; keep their layout and refine the type; keep their colours and pick the right foil.
- **Their words, names and numbers never change** (Art Read rules stand).

## 6. What the customer sees, and when (the sequence)
1. **Quote (unchanged):** renders are built from **their original art** (Art Read Lanes 1–2), with no vector work before payment, so we don't spend tokens on quotes that never convert. Lane 3–4 concepts follow the playbook. **New:** the Art Read line lists any element below a v2 floor (now rare) and, for AI art, "noise candidates: …", so the proof team knows from the start.
2. **Proof v1 (after payment, built with the plates):**
   - the flat 2D proof from the plate master;
   - the **"Your art / What prints" panel** whenever fidelity is not silent OK (hard fail if missing);
   - for AI art: "As you sent it" + "Our take";
   - **one photographic render seeded from the final plate master** (materials only, house style) whenever any mark was redrawn, so the photo they approve is what prints. Budget: at most 2 renders per order, cheapest model that holds the detail.
3. **The message names the change honestly, in plain words** ("your wave keeps its spray; we joined three tiny dots that would fill in"). Never understate it ("a little bolder" for a new shape is a QA fail).
4. **After approval:** unchanged (vendor in the same run). A later visible change needs a new proof the customer OKs (override 2026-10-07 §2).

## 7. Learning loop
- Designer grades carry chips `lost_character`, `over_simplified`, `ai_noise_kept` and `fidelity_ok` (FEEDBACK-LOOP-1). Every one becomes a `feedback_events` row tied to the order, proof version and plate file.
- **Before any redraw,** the builder reads the last 30 days of `lost_character` / `over_simplified` grades and their human fixes as anti-examples.
- **Regression set** for any engine change: 0726, 0745, 0749, 0769, 0504, 0773. The new engine must keep each signature at "silent" or "visible" fidelity, never "redesign".
- Three or more of the same chip within 14 days creates a draft rule. Austin or Bailey promotes it.
