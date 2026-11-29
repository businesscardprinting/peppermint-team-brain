# Quote Autopilot: playbook amendments (2026-10-01, rev 2)

These amend `claude/quote-autopilot-playbook.md`. **Where they conflict with the playbook, these win.** Austin set them on 2026-10-01 after reviewing the first autonomous quotes.

## A1. A render goes with every autonomous quote (replaces playbook section 5.4)
Every quote that goes out without a human attaches **both**:
1. a Higgsfield `nano_banana_pro` photoreal product shot;
2. the clean 2D front/back layout it was built from.

This applies to Studio leads, emailed briefs, reorders and small orders alike. "Exact reorder" and "under $250" are no longer exceptions.

**House photo style: always dark and moody.** Light scenes keep creeping in (on 2026-10-01 the QR-1227 render came back with a bright window), so put these phrases in every prompt:
- "low-key studio photograph, pure black background, the cards on a black honed stone plinth, single soft key light from the upper left, deep shadows, no windows, no interior, no daylight, no white or light surfaces anywhere in frame".
- "shallow depth of field, no hands, no extra text".
- Before attaching, check the result: anything bright in the background (windows, walls, linen) means **regenerate once** with "pure black background, no window" moved to the front of the prompt.

**Format:** keep 4:5 vertical at 2k as the master. It fills a phone screen in email and Instagram. Add a 3:2 landscape version only if the quote-page hero needs one.

**Where the artwork comes from, in order:**
1. The customer's files (`quote_requests.file_urls`, ticket attachments in `support-attachments`, message `file_urls`). To read private storage, sign the paths in the admin browser tab with the logged-in session.
2. The Studio concept (`visualizer_sessions`: uploads and locked concept).
3. **Reorders:** the last proof on file. Order `production_notes` hold the spec. Search Google Drive for the order or Woo number, the customer's name and the company. Proofs are named like `<id>_Proof_v00N.pdf` or `<id> <Company> - Proof - vN - flat.pdf`. Crop the "SAMPLE / MOCK UP" front from the latest proof.
4. Logo only (website, email signature): build the layout from their wording and brand colors with Pillow and fontTools.
5. Nothing at all: still build a typographic layout from their name, title and contact details. Label it a concept in the message.

If a render can't be produced, **HOLD**. Don't send a quote without one.

Read the render before attaching it. When small type drifts, keep it, but make sure the 2D layout is attached, and say the layout is what the proof is built from.

In the message, one honest line: the photo is a realistic preview generated from their file, tiny details can differ, and the digital proof is the exact version that they approve before anything prints. (A quiet "AI-generated preview" tag on the quote page is pending; see `claude/quote-system/lovable-prompt-quote-hero-render-2026-10-01.md`.)

## A2. Markup (replaces the markup lines in playbook section 4)
Two goals, balanced on every quote: **convert to a paid order** and **maximize margin**.

- **Hard minimum: 2.5× landed** (landed = production + shipping + $30 fixed). The minimum covers prepress time, shipping, taxes and profit. **Normal range: 2.8–3.3×.** Go higher when we handle the design, or for premium dimensional builds (letterpress, deboss, duplex, foil plus impression).
- **Kids, personal and hobby pieces: floor 2.0×.**
- **Allowed below 2.5×, only for a stated reason, logged in `internal_notes`:**
  - a clearly long-term repeat account;
  - a large multi-item or multi-set order;
  - a deliberate loss leader that captures something meaningful for the business.

  "Price-competitive" and "our website is cheaper" are **not** reasons.
- **Our website prices don't pull a quote under the floor.** The old rule "don't quote above our own website" is what dragged QR-1232 and QR-1233 down to about 1.55–1.6×. Use the site as a reference only. If the floor lands above the site price for the same build, quote at the floor and list the site ladder in the run report as "site underpriced".
- **Reorders:** start from the last price paid and add about 5–7% for each year since that order. Example: 3 years ago means about +15–20%. Then make sure the result is ≥ 2.5× today's landed. Don't hold an old price flat.
- **Price points:** follow the playbook (≤ 2 options, ≤ 4 price points). When a customer asks for many variants, lead with the sexiest build as the recommendation (e.g. true letterpress plus deboss on 48pt) and list the rest as "+$X" or "−$X" lines.

## A3. Multiple sets, names or art versions on one order
Shared costs are paid once: paper, foil color, ink mix, make-ready, wash-up, proofing, and the logo foil/deboss die or plate. Each extra set only repeats its own text plate, plate change, paper and run, duplexing, edge paint, cutting and packing. Price it like this:

- **Set 1 = full price. Each additional set of the same build = about 60% of set 1. From set 5 on = about 55%.** Calibrate with Hank's "additional name, same run" cost, and stay above that cost × 2.0. A combined quantity doesn't earn the bigger-run break: 4 × 250 is priced as 4 sets, not as 1,000.
- **Show it as a per-set table in the quote**, for example at 250 per set with set 1 at $650:

| Sets | Total | Per set |
|---|---|---|
| 1 | $650 | $650 |
| 2 | $1,040 | $520 |
| 3 | $1,430 | $477 |
| 4 | $1,820 | $455 |

  In `options[].tiers`, use qty = total cards and say "N sets × 250" in the option specs.
- **Conditions:** all sets run together on the same stock, foil, logo and quantity. Names added later are priced at the reorder rate, and tooling stays on file.
- **When a version needs its own tooling**, price it at 80–100% of set 1:
  - a different logo or foil art;
  - a different foil color;
  - a different paper or duplex color;
  - a different emboss or deboss;
  - a different die-cut.

  A different edge color is only a small add-on.
- **When the name itself is foil-stamped**, add a small per-name die: roughly $25–45 at cost.
- **Sources** (research, 2026-10-01):
  - Letterpress Commons cost breakdown;
  - Boxcar plate pricing;
  - 4OVER4 "Total Sets";
  - PrintKeg "250 of 4 files = 1,000";
  - MOO Printfinity;
  - Mama's Sauce Wired job, 8 names on a shared run.

## A4. Race guard before writing or sending
Right before writing `options` and again right before clicking Send, re-check:
- `status = 'new'` and `quoted_at is null`;
- no `HELD`, `READY` or "Austin is quoting" internal note since the claim.

If either check fails, stop and report. A HOLD note posted mid-run must win. (On QR-1233 the run sent after Cowork had posted a HOLD.)

## A5. Conversation composer: selector fixes (amends 7.7 and 11.6)
- The internal-note switch is **`#internal`**. `document.querySelector('[role=switch]')` returns the "Keep their artwork exactly" switch in the Production preview panel. Never use it.
- **Attachments in the composer:** click the button containing `svg.lucide-paperclip`. That adds a second `input[type=file]` (multiple, long accept list); the other one is "Upload Proof", so leave it alone. Set its `.files` from a `DataTransfer` and dispatch `change`. Expect the text "N files ready — click Send to deliver".
- Clicking the Send button by ref can fail when the pane isn't drawing. A JS `.click()` on the same button works.

## A6. Adding a render to a quote already sent without one
- Use the Conversation composer: the preview, the layout and a short note (60–110 words plus the contact block).
- Register it as the next follow-up (`🤖 Follow-up #N sent · msg=<id> · variant=render-addon …`), so it doesn't read as a human staff message and kill the sequence.
- Then update `internal_notes` with `render_attached: yes`.
