# STAFF-ASSIST-9 · The assistant can change the quote (with one Go), and "Requote" stays on the same quote

BUILD only, do not publish. Code only: no migration, no new edge function, no new AI routes. If something below truly needs a migration, skip that part and tell me.

## Why (real case, 21 Oct)
Bailey (creative account rep) is learning the floating staff assistant. Two things happened in 10 minutes:

1. **QR-2026-1501 (Axel).** We agreed a new deal by text yesterday: 250 sheets, 70lb offset, $195, text + border only. Axel emailed "I can't find the updated quote." Bailey typed: "can you send an updated quote for 250 sheets at 70lb press for $195." The assistant answered: "I can't send it or change the quote. I drafted a reply for you to send from the composer." It did find the deal in the SMS notes and the right facts, but it left her at a dead end. Adding one option to a quote is exactly the 30-second job Austin wants staff (and the assistant) doing.
2. **QR-2026-1520 (Donald).** Bailey pressed the **Requote from notes** chip. The assistant ran `create_staff_ai_quote`, which made a NEW quote, QR-2026-1525. 78 seconds later something closed it as "Duplicate request" and merged it back into QR-2026-1520 (internal note "Merged into QR-2026-1520. 0 file links, 0 registered files, 0 orphan uploads recovered"). So no requote ran. The assistant had told her "Watch for the new prices and the rerender when it finishes." That never happened, and the customer waited.

Austin's lens: every daily task, for every role, as quick and as error-proof as possible. Staff should never have to guess whether the assistant can do something, and should never be told "watch for it" about a job that has died.

## 1. New tool: `propose_quote_change` (quote records only)
- The model builds a change set from the staff request plus the record context (quote options, notes, SMS/call notes from Conversations, thread). Supported changes: **add an option**, **edit an option** (name, description, specs, tiers qty/amount, recommended flag), **remove/hide an option**, **shipping line** (add/remove/change), **discount up to 15%**.
- It renders a **Quote change card** in chat: a before → after table for each option touched, the new tier prices, and one "Why" line (for example "Agreed with Axel by text, 20 Oct 21:51 UTC"). Buttons: **Apply to quote** (this is the Go), **Open in quote editor** (opens the existing editor prefilled with the change, so staff can tweak), **Cancel**.
- **Apply** saves through the SAME code path the admin quote editor uses (same validation, `options` shape, `pricing_updated_at`, any triggers). Don't write a second save path. Then it posts one internal note on the quote: "✏️ <first name> via assistant: <one-line summary> · reason: <why>".
- **Never sends anything to the customer.** Right after Apply, the assistant puts a short reply in the composer (via `write_customer_message`) with the direct `/quote/…?t=…` link: "Option added, choose it and check out, a designer starts your proof." Staff press Send. The card's secondary button is **Apply + put reply in composer**.
- **Guards (show, don't silently block):**
  - Discount over 15%, refunds, credits → blocked, with the reason "Needs Austin" and a one-click "Ask Austin" (existing Needs you path).
  - If the cost book has data for the build: show the rough markup. Under 2.5× → amber line "Below our usual margin, check before applying" (still allowed).
  - No cost data → grey line "No cost data for this build" (allowed).
  - New price more than 40% under the nearest current tier at the same qty → amber "Big drop, confirm where this price came from"; the Why line is required (prefill it from the notes when found).
  - Firewall: no vendor names, costs or margins ever appear in option text or the customer reply. Margin lines are staff-only.
- Cost: one normal assistant turn; the Apply is a $0 write. Counts against the user's existing daily budget only for the model turn.

## 2. "Requote" stays on the same quote
- On a quote page, rename the chip **Requote from notes** → **Requote this quote**. It must NOT call `create_staff_ai_quote`. It hands the job to the Quote Autopilot on the SAME quote: insert an `agent_inbox_notes` row (`to_agent='quote-autopilot'`, `quote_id`, body = the staff brief, `source_kind='staff-assistant'`, `created_by` = staff user), and post an internal note "🔁 Requote requested by <first name>: <one line>". Default mode: staff review (the autopilot posts the draft as an internal note and holds the send ~1 h for edits).
- Keep `create_staff_ai_quote` for brand-new projects only (the **New AI quote** button and "new customer / new project" asks). If the target email already has an open quote, the assistant asks: "Donald already has QR-2026-1520 open. Requote that one instead?" with **Requote QR-2026-1520** as the primary button.
- **Find what closed QR-2026-1525 at 2026-10-21 15:12:36 UTC** (duplicate detection / `merge_quote_into` / `duplicate_quote_admin` / `link_possible_duplicate_quote` or a staff click on a "possible duplicate" banner). Make sure a quote with `quote_origin='staff'` is never auto-merged. If a staff quote is merged by a person, post an internal note on the surviving quote naming the merged staff brief, so the work isn't lost. Tell me what you found.
- Make the chips on a quote page read as two clear speeds:
  - **Change the quote** (I know the change: price, option, shipping) → `propose_quote_change`, seconds.
  - **Requote this quote** (needs the pricing brain, renders or a vendor check) → Autopilot, about an hour.
  - Keep **Customer update**, **Render it**, **Vendor RFQ** as they are.

## 3. Honest status for anything handed off
- Any chat card that hands work to an agent shows a live status pill, derived from existing data (no migration): Requested (note unread) → Working (note `read_at` set) → Draft ready (internal draft note on the quote) → Sent (customer message from that agent) → or **Stopped** (quote closed/merged, or no pickup after 2 h). On Stopped, say why in one line and offer the fix (for example "Merged into QR-2026-1520 · Requote QR-2026-1520").
- Remove "watch for it" style wording unless the card has a pill.

## 4. When the assistant can't do something
- First line = what to press, with the button right there (deep link to the editor section, composer, Needs you). Then at most three short bullets of context. No dead ends: "I can't" must always come with "here's the one click that does it".

## Firewall + don't touch
- Staff-only. Nothing new appears in the customer portal or customer emails except the reply the staff member sends themselves.
- Don't touch: pricing rules, Stripe, publish, `proof.upload`, the Anthropic relay, STAFF-ASSIST-5 page-aware chips (beyond the chip rename/split above).
- New code uses `Shell`/`FormMeasure` for widths and `chunkedIn()` for any `.in()` list.

## Tests + smoke
- Tests: change card renders before → after for add/edit/remove; Apply calls the editor's save path and writes one internal note; >15% discount blocked with "Needs Austin"; big-drop amber needs a Why; no vendor/cost strings in the customer reply; "Requote this quote" inserts an `agent_inbox_notes` row and never creates a quote; New AI quote with an existing open quote shows the "Requote QR-… instead?" choice; status pill transitions incl. Stopped on merged.
- Smoke (read-only, don't Apply on real quotes): on QR-2026-1501, ask "add 250 sheets 70lb offset at $195, text and border only" and report the change card contents (don't press Apply; Bailey or the autopilot owns that thread). On QR-2026-1520 show what the chips now say. Report AI cost.
- Add 4–6 plain lines to the assistant section of `docs/team-training-admin.md` and `src/data/training/admin.md`: "Know the change? Say it ('add 250 at $195 on 70lb') → check the card → Apply → Send the reply. Need a fresh price or renders? Requote this quote. New customer or project? New AI quote."

Run the full `bun run build` (all prebuild guards + vite build) and fix until it exits 0. Reply with: commit, files, tests, smoke results, what closed QR-2026-1525, AI cost, and a one-line rollback.
