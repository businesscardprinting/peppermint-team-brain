# Reprints and proof text: get the words right, and make a reprint carry the fix (Austin, 9 Oct 2026)

Wins over older playbooks (standing override 2026-10-09, Annie @ Hidden Gem). Case: `claude/quality/rpp-2026-0543-hidden-gem/00-status.md`. Builds: PROOF-TEXT-1 and REPRINT-2 (Lovable, sent 9 Oct ~03:20 UTC, live after Austin publishes).

> Austin: "Encode our learning and experience from situations like this into our system, into our agentic teams and our human teams as well … scanning for things like this … an obvious English mistake, a spelling mistake, or a letter missing where we know it probably should be … warnings … to draw the humans' attention to it, not just the agentic teams." / "This isn't the first time that we've sent a project to reprint and had the same mistake done twice."

## 0. Who pays for a reprint (Austin, 10 Oct 2026, Telegram, on Curtis @ Hoja PP-2026-0622)
> "If it's their fault they need to pay 50%, 60%. We give a 40% discount."
- **Customer's fault** (they approved the proof and changed it afterwards, or the error is in art they approved as-is): the reprint is offered at **40% off**, so the customer pays about 60% of the original price. Money still goes through Austin's Ask until this is confirmed in Needs you as a standing price rule; agents state the reprint price only after Austin confirms the number for that order.
- **Our fault or the vendor's**: the reprint is on us (Terms §8). Lost-before-pickup (vendor never handed it to the carrier) is the vendor's cost.
- Always offer the cheaper honest alternative too when there is one (e.g. ship the finished run as is).

## 1. Read every word before anything goes out (agents and humans)
Applies to every proof version, every render or layout sent to a customer, and every plate in a print package.
1. **Read the actual file, not your build notes.** Rasterize each side at ≥ 300 dpi and read every line letter by letter. `prepress_reviews.text_check` written from your own source text is not a read of the file.
2. **The last character of every line**, and anything near the trim or artboard edge, gets a second look. The 0543 miss was two clipped last letters (HYPNOTHERAPIS, .CO).
3. **Compare with what the customer gave us:** names, titles, phone (digit count), email and URL (TLD, the @, matching domain), address. On revisions and reprints, compare with the last *approved* proof and list anything that changed that they didn't ask for.
4. **Check English:** misspelled words, doubled words, missing words, wrong capitalisation in a line that's otherwise consistent. Logos and script marks are art; don't "correct" them.
5. **Write it down:** internal note `🔤 Text check: ok | amber | red · <n> lines read · <first issue>`. Agents add a `checked` Journal step.
6. **Red = don't send.** Fix the file and build a new version. If a red is a false alarm, say why in the note.
7. **Humans (Tom, Aurora, Bailey, Francis):** before you upload or approve-on-behalf, read each line out loud from the file at 100%, front and back. Initial the internal note ("read by Tom").
8. **Tell humans, not just agents:** any red you find on a proof or plate that was already sent or published → a Needs you item ("Annie @ Hidden Gem: proof says HYPNOTHERAPIS, expected HYPNOTHERAPIST") plus an `agent_inbox_notes` row to the thread owner, the same run.
9. **Customers never see our flags** on their proof image. The customer gets a clean proof and, once PROOF-TEXT-1 is live, a "Read every line" list above Approve.

## 2. Reprints: which order to start from, and what has to come with it
1. **Start the reprint from the order whose approved proof is the art that should print.** Usually that is the newest order in the chain that has a corrected, approved proof (for 0543 that was RPP-2026-0543, so the new one is RRPP-2026-0543). If the art never changed, the original order. The number follows automatically (R + parent).
2. **Record it properly:**
   - the exact defect in one line ("back: missing T in HYPNOTHERAPIST and M in .COM"), never a pasted customer email;
   - cause (`content_error`, `colour`, `foil_or_finish`, `impression`, `cut_or_size`, `stock`, `damage_in_transit`, `quantity`, `other`);
   - attribution (`our_error`, `vendor_error`, `carrier`, `customer_approved_as_is`, `undetermined`);
   - all of it in `order_reprint_facts` plus an `order_events` row.
3. **The approved proof comes with it** (copied as proof v1 with the original approval time and approver). If the art changes, a new proof and approval come first; status `proofing`, nothing goes to a vendor.
4. **The reprint gets its own published package.** Never a Drive link, never "same as last time", never a package from before the approved proof. Files are named with the reprint number (`RRPP-2026-0543_BACK_1-FOIL-HOLO_v01.pdf`).
5. **Vendor instructions on every content, colour, finish or impression reprint:**
   - "Print ONLY these files. Make NEW plates/dies. Do not reuse anything from <parent>/<root>";
   - an old-vs-new picture of what changed;
   - a photo of the new plate/die film before printing;
   - a daylight photo of a finished piece before shipping, and **no shipping until we reply GO**;
   - ask which files or dies were used on the failed run, so we learn whose step broke.
6. **GO check:** the thread owner (Orders Autopilot by default) compares the finished-piece photo to the approved proof, word by word (section 1), then replies GO in `production_messages`. Red = FIX. The customer gets the photo too (we promise them a look on reprints).
7. **No generic status email to the customer** when a reprint is created; the thread owner writes to them in the house voice.
8. **Until REPRINT-2 is live,** do 1–7 by hand. Worked example: RRPP-2026-0543, 9 Oct 2026:
   - order `8819a965` with a `print_ready` artwork status and a vendor note;
   - item copied at $0;
   - proof `273785a3` carried;
   - `order_reprint_facts` on both reprints;
   - `vendor_assignments` + `order_item_vendor_assignments`;
   - plates uploaded with `agent_upload_ticket`, then `order.publish_print_package` with `payload.files` + `proof_id` (package `b5baf0d4`, vendor emailed);
   - `production_messages` `1ccb48ab` with the comparison image.

   **Gotcha:** inserting `order_items` as the DB owner trips `enforce_customer_orders_update_scope`, so run `select set_config('request.jwt.claims','{"role":"service_role"}',false);` first in the same query.

## 3. Every run (Orders Autopilot)
- Open reprints with a vendor assigned but **no own published package**, or a package older than the latest approved proof in the chain: fix them (build or carry the right package, re-alert the vendor) or post why not. List on 9 Oct: RRPP-2026-0417, RPP-2026-0528, RPP-2026-0539, RPP-2026-0537, RPP-2026-0339, RRPP-2026-0469, RPP-2026-0401, RPP-2026-0161, RPP-2026-0073-2, plus RPP-2026-0416 (no vendor). Some may be stale statuses (already shipped): check tracking before touching.
- Reprints never carry a raw customer complaint as `production_notes`; rewrite it as the exact defect + the fix.
