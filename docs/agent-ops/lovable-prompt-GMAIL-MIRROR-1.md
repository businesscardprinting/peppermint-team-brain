# GMAIL-MIRROR-1 · Lovable prompt (morning dev window, BUILD only, Austin publishes)

Written 3 Nov 2026 ~20:10 UTC by Cowork (Austin: "schedule an implementation, and Lovable to copy that into the quote messages in the morning dev run"). Sent by the one-shot scheduled task "GMAIL-MIRROR-1 morning send" on Wed 4 Nov ~06:07 UTC. Nobody else sends it.

Why: when an Ops Bus guard holds a live directive from Austin, agents send the same text from info@ Gmail (override 2026-11-03 "live sends go through the quote thread"), then must mirror it onto the quote/order thread so the record stays in one place. Agents can't insert `quote_messages` / `order_messages` directly (the session permission check refuses raw inserts), so the mirror step keeps failing. Today it left Austin's urgent artwork email to Coastal Carolina University (QR-2026-1773) missing from the quote page.

## Prompt (send as is)

# GMAIL-MIRROR-1

Add an Ops Bus action that records a message we already sent outside the platform (from the info@ Gmail inbox) onto a quote or order thread, then use it once to backfill one message. BUILD only, no publish.

1. **New Ops Bus action `thread.mirror_external`** (works with `quote_id` or `order_id`, same thread resolution as `thread.post`, including merged/converted quotes).
   - Payload: `message` (HTML, required), `channel` ('gmail' only for now), `external_message_id` (required, the Gmail message id), `external_thread_id` (optional), `sent_at` (ISO, required), `to` / `cc` (optional arrays of emails), `actor`.
   - Inserts one **customer-visible (non-internal)** message on the thread with `source = 'email'` and `automation = 'gmail_sync'`, timestamp = `sent_at`, sender = the acting user.
   - **Never emails anyone**: no customer email, no CC/collaborator copies (`access-grant-copy`), no push. It records a send that already happened.
   - **Idempotent** on (`channel`, `external_message_id`): a second call returns the existing message id and does nothing.
   - Not a send, so the timing guards (10-minute spacing, customer business hours, 36 h cadence, human-post stand-down) do not apply. The firewall/banned-words lint still runs and only **warns** in the result, because the text is already out.
   - Counts as an outbound touch: update `last_staff_message_at` (quote) or the order equivalent so the Closer, the spacing guard and the stall watchdog see it.
   - Also writes one internal audit note on the same thread: "📨 Mirrored from Gmail <external_message_id> (sent <sent_at>, to …, cc …). Not re-emailed."
   - Add it wherever Ops Bus actions are registered and documented (registry, toolbelt/console docs, `AGENTS.md` one line). Tool name for any model tool list: `thread_mirror_external` (snake_case only).
2. **Backfill once, after the action is built** (run it through the new action, or an equivalent one-off data step that produces the same rows):
   - quote **QR-2026-1773** (id `7ef62493-d29f-4189-a7bf-0e67709acf5c`), acting user `1577f4c6-99f0-48e0-8e20-91d52406a2da`
   - channel `gmail`, external_message_id `1a1a2feb0bc83375`, external_thread_id `1a1a2feb0bc83375`, sent_at `2026-11-03T20:00:00Z`, to `acrandell@coastal.edu`, cc `zwolfea@coastal.edu`
   - message (exact HTML):
     `<p>Hi Zoe and Alli,</p><p>One urgent ask: <b>please send the vector PDF artwork as soon as you can, ideally today.</b> It's the only thing standing between us and your proof, and with it we start proofing tonight or first thing tomorrow morning.</p><p>What we need:</p><ul><li>The <b>TEMPO title and the line of type under it</b>, for the front cover and the back cover</li><li>As a <b>vector PDF</b> (or AI/EPS), 100% black on white, type outlined if you can</li><li>If you only have a Photoshop or InDesign file, send that and we'll build the emboss file from it</li></ul><p>And one line on how your bindery binds it (saddle-stitched, perfect bound or sewn), so we know whether to score one fold or two.</p><p>Just reply to this email with the file attached. Thank you both!</p><p>Austin</p>`
   - Then mark the held portal copy of the same text, agent_commands row with idempotency_key `cowork-qr1773-artwork-urgent-20261103` (status blocked_by_policy), as `superseded` with reason "Sent from Gmail 1a1a2feb0bc83375 and mirrored by GMAIL-MIRROR-1", so nobody releases it from Needs you and sends a duplicate. Do the same for `cowork-qr1773-alli-invoice-20261103` (reason "Resent as cowork-qr1773-alli-invoice-20261103-b, done").
   - Verify: exactly one new non-internal message on QR-2026-1773 with automation `gmail_sync` and that Gmail id; **no** new rows in `email_send_log` for acrandell@coastal.edu or zwolfea@coastal.edu from this job.
3. **Tests:** idempotency (second call = no new row), no email/CC copy enqueued, timing guards skipped, lint warns but doesn't block, converted-quote routing to the order thread, audit note written.

Report: files changed, migration name (if any), the backfilled message id, the two superseded command ids, and test results. Run the full build and fix until it passes.
