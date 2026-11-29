> Sent 22 Oct 2026 ~07:35 UTC, `umsg_01m5h8hxpjf0zvaatba0468zrr`, build only. Text below = what was sent.

# STAFF-ASSIST-10 · Closing Moves: one brief from staff → the agents rebuild proof, render, price and reply as one pack

BUILD only, do not publish. One small additive migration is OK (one new table, below). No new edge function (host any server piece inside an existing function). No new AI routes: reuse the assistant's existing tools and model routing.

Builds on STAFF-ASSIST-4/6/7/9 (`propose_quote_change`, Quote change card, `write_customer_message`, `revise_layout`, `proof_draft`, `edit_image`, renders, canvas tiles, Go cards, budgets). If STAFF-ASSIST-9's `propose_quote_change` is not in the code, stop and tell me.

## Why (Austin, 22 Oct)
Real case, QR-2026-1498 (Roberto @ Vatican Realty Group). The AI quote and renders got him excited but the price was high. He called Austin. Austin looked at the art and made a call: simplify the crest for foil, deboss everything, land 250 at $595 / 500 at $695, keep the original as an alternative. The agents then rebuilt the 2D proof, the render, the prices and the message, and it went out. Austin made one decision. The agents did everything else.

Austin wants the team (Bailey, Francis, Tom, Aurora) to do exactly this from the robot assistant: the human reads the customer and calls the move ("tweak the proof", "land it at $X", "offer 10%", "coupon"); the agents execute the whole sequence; the human checks and sends. Today each piece is a separate request (layout, render, change card, draft), so staff don't chain them. Last 7 days the team ran only 7 assistant requests on quotes in total. The plumbing exists; the sequence and the habit don't.

## 1. "Closing move" on a quote page
- New chip on quote pages, first in the row: **Closing move**. It opens a small picker of move chips (section 2) plus a free-text box with the placeholder "What did the customer say, and what's your call?"
- The model turns the brief into a **plan** over existing tools. Up to four steps, only the ones the brief needs:
  1. **Design:** a revised 2D proof from the quote's latest proof/plates/layout tile (`revise_layout`, then `proof_draft` for the sheet). Internal tiles on the canvas, rasters only.
  2. **Render:** 1–2 renders of the NEW build, seeded from the new 2D proof (not from the old render). Default 1 hero; 2 only if the brief asks for a comparison.
  3. **Price:** a `propose_quote_change` change set. Add a **target-price mode**: "land 250 at $595" back-solves the tier amounts; "keep the original as an alternative" keeps the old option unrecommended and makes the new one recommended. Whole-dollar prices only (no cents). Coupons use the existing quote discount path with a label (e.g. "Coupon ROBERTO10 applied: 10% off"); if a target total is given with a coupon, back-solve the list price so the total after discount lands exactly on the round number, and refuse when no cent value lands exactly.
  4. **Reply:** a `write_customer_message` draft in house voice that explains the change in two or three short lines, names what improved (not what was cut), and lists the attachments (new proof raster + renders). Direct `/quote/…?t=…` link.
- **One Go card for the whole plan:** each step in one line, the estimated cost of each, and the total (e.g. "Revise proof · 1 render · price change · reply ≈ $1.40. Go?"). Staff can untick a step before Go. Go is single-use, 15 minutes, as today.
- If the brief needs fresh vendor pricing or a new build the cost book doesn't cover, say so in one line and offer **Requote this quote** (STAFF-ASSIST-9) with the brief prefilled, instead of guessing.

## 2. Move chips (data, not code)
`src/data/staff-ai/closing-moves.ts`. Each move: `id`, `label`, `whenToUse` (one line), `briefTemplate` (prefills the text box with blanks to fill), `steps` default, `authority`. Initial set:
- **Simplify & re-price** (design + render + price + reply): "Simplify ___ for ___, land ___ at $___. Keep the original as an alternative."
- **Land it at a price** (price + reply, design only if the brief asks): "Get ___ to $___ all-in. Tell me what had to give."
- **Good / better / best** (price + reply, optional render): "Add a simpler option at about $___ and a richer one with ___. Recommend the middle."
- **The standard version** (price + reply): offers the matching self-serve product as a cheaper option with its product link, when one exists for the spec (look up our own catalogue/Buy Now products; never a vendor name).
- **Show it** (render + reply): "Render ___ vs ___ side by side on ___."
- **Coupon nudge** (price + reply): "Add a ___% coupon labelled ___, valid until ___."
- **Comp a sample kit** (reply + the existing comped-kit path if the code has one; otherwise an internal note to Bailey with the address ask).
- **Book a call** (reply only, with the existing booking link).
Order on screen: value moves first, coupon last (Austin's rule: try value before discount).

## 3. The Closing pack card (result)
One card in chat when the steps finish:
- Top: move name, who called it, the brief (one line).
- Thumbnails: new 2D proof (front/back) and render(s), each opens Inspect (pins work, "Revise with N notes" re-runs only the design and render steps and updates the same pack).
- Price: the STAFF-ASSIST-9 before → after table with its margin line (see section 4).
- Reply: the draft text, editable inline.
- Buttons: **Apply + put reply and images in composer** (primary; Apply = the same save path as the quote editor; images go in as attachments on the composer, rasters only), **Redo a step** (menu: design / render / price / reply), **Ask Austin** (when red), **Discard**.
- Nothing is ever sent to the customer by the assistant. Staff press Send in the composer.
- If any step fails, the card still shows the steps that worked, marks the failed one with the one-line reason and a Retry.

## 4. Authority ladder (show, don't silently block)
Read thresholds from an owner-only setting (`studio_tuning_overrides` key `closing_move_authority`, default `{ "max_discount_pct": 15, "amber_below_markup": 2.5, "red_below_markup": 2.0, "big_drop_pct": 40 }`), so Austin can change them without a build.
- **Green:** markup ≥ 2.5× on cost-book landed cost and discount ≤ 15% → Apply.
- **Amber:** 2.0–2.5×, or new price more than 40% under the old tier → Apply allowed, Why line required (prefilled from the brief), saved in the internal note.
- **Red:** under 2.0×, discount over 15%, refunds, credits, source-file release → Apply hidden; **Ask Austin** posts the whole pack to /admin/agents → Needs you as one card: customer first name @ company, project in plain words, the new proof + render thumbnails, before → after prices, the staff member's pick, and the default if Austin is silent (default = "not approved, staff offers the green version instead") with a 24 h deadline. One-tap Approve applies the change exactly as staged.
- **Grey:** no cost data → Apply allowed, the card says so.
- Margin numbers are staff-only. Never in the reply, option text, filenames or images. Run the existing firewall check on the reply and on option text; vendor/cost words block Apply until removed.

## 5. One voice
- On Go, post an internal note `🤖 Thread hold: staff:<first name> · closing move in progress` on the quote (same convention the agents already read), so Quote Autopilot and the Quote Closer stay off that thread.
- The hold releases automatically 24 h after the staff member sends the reply, or when they press **Release** on the pack card, or if the pack is discarded. Post a short internal note on release.
- If another hold already exists on the thread (Austin, Cowork, another staff member), the Go card says who holds it and offers **Ask them** (internal note mention) instead of Go.

## 6. Live Chat: the same move from the chat desk
On /admin/livechat the assistant has no record today. Pass the open chat as context (visitor name, email, last 10 messages). If that email has an open quote, set the record chip to that quote so Closing move works there; the reply draft goes to the live chat composer (not the quote composer), and Apply still changes the quote. If no quote exists, offer **New AI quote** from the chat (existing tool) with the chat text as the brief.

## 7. Moves log + Wins board ($0, no AI)
Migration (additive): `staff_closing_moves` (`id`, `quote_id`, `user_id`, `move_id` text null, `brief` text, `steps` jsonb, `cost_cents` numeric, `price_before_cents` int, `price_after_cents` int, `authority` text, `applied_at`, `reply_sent_at`, `asked_austin_at`, `austin_decision` text null, `outcome` text check in ('open','paid','lost') default 'open', `outcome_at`, `created_at`). RLS: staff read all, insert own; owner updates `austin_decision`.
- Write the row on Go; set `applied_at` on Apply; set `reply_sent_at` when that staff member's next customer message on the quote is sent within 24 h; set `outcome='paid'` when the quote becomes a paid order (hook into the existing quote → order path or a trigger), `lost` when the quote is archived/lost.
- **Wins board**: a tab in the assistant panel header menu (**Wins**) and a section on /admin/ai-usage. For staff: this week and last 30 days: moves, sent, closed, booked revenue, and a list of moves that closed (who called it, move, before → after, days to pay). Each person sees the team list (names credited). Plain SQL, no AI.
- If a daily or weekly staff task/digest email is generated in the app code, add one Monday line per staff member: "Last week: N closing moves, M closed, $X booked. Best move: <name> on <customer first name @ company>." Reuse that email; no new cron. If no such email exists in the app, skip this and tell me.

## 8. Training page
Add `src/data/training/closing-moves.md` with the EXACT content of the attached file `closing-moves.md` (byte for byte; report its sha256, expected `20c379f00164ec845b079b604b839207613360590ac9a124d55af0f9618459a2`), and a **Closing moves** tab on /admin/training next to the **AI Assistant** tab from STAFF-TRAIN-1, visible to every staff role, deep link `?doc=closing-moves`. In the Closing move picker, a small "How to call a move" link opens it. If STAFF-TRAIN-1 isn't in the code yet, add the tab in the same way it would have and tell me.

## Don't touch
Pricing rules and ladders, Stripe, publish, `proof.upload` (proof drafts stay internal, Review Desk path), the Anthropic relay, budgets (existing per-person caps apply to every step), STAFF-ASSIST-5 page-aware chips. New code uses `Shell`/`FormMeasure` for widths and `chunkedIn()` for `.in()` lists. Keep the card readable on a 1280×600 laptop window and on the phone sheet.

## Tests + smoke
- Tests: plan builder picks only the steps the brief needs; target-price back-solve (incl. coupon landing on an exact whole-dollar total, and refusal when impossible); green/amber/red/grey lines from the settings; red hides Apply and creates one Needs you card with thumbnails, prices, pick, default and deadline; firewall blocks vendor/cost words in reply and option text; hold note on Go and release paths; an existing hold shows "Ask them"; Live Chat with a matching open quote sets the record chip; `staff_closing_moves` row lifecycle (Go → Apply → reply sent → paid); Wins board query.
- Smoke (read-only, never Apply or send on real quotes, never post a hold on a live thread): on QR-2026-1498 run a Closing move with "He loves it but it's too expensive. Simplify the crest for foil, deboss everything, land 250 at $595 and 500 at $695, keep the original as an alternative." That thread already carries a Cowork hold (Austin is quoting it directly), so expect the Go card to show "Ask them": report that, plus the plan, steps and cost estimate; then run only the price step in dry-run and report the before → after table and the ladder colour. Report AI cost.

Run the full `bun run build` (all prebuild guards + vite build) and fix until it exits 0. Reply with: commit, files, migration name, tests, smoke results, AI cost, and a one-line rollback.

_Attached file: `claude/team/training/closing-moves-2026-10-22.md` (sha256 20c379f0…59a2)._
