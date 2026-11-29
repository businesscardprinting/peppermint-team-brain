# Toolbelt: where everything lives (read at orientation; don't rediscover it)

v1, 9 Oct 2026. When something here is wrong or missing, fix that line in place (small edit, no rewrite of the rest). Phone numbers and personal contact details live in the people files in memory, not here.

## Platform (Lovable)
- **Project id:** `29d6005c-819c-4a6e-8805-422ccd239572` (send_message, query_database, list_messages, list_edits, read_file). Live build: `https://www.printpeppermint.com/version.json`.
- **Sending rules:** top of `claude/command-center/ACTIVE-BOARD.md`. One job per message; end every build prompt with "run the full build and fix until it passes". Publish is Austin-only.
- **SQL as Austin:** user id `1577f4c6-99f0-48e0-8e20-91d52406a2da`.
- **Main tables:** `quote_requests`, `quote_messages` (`is_internal`), `orders`, `order_messages`, `production_messages`, `order_item_vendor_assignments`, `vendor_quote_requests`, `files` (filter `context_number`), `agent_commands` (Ops Bus: `action`, `payload`, `idempotency_key`, `dry_run`), `agent_inbox_notes` (`to_agent`), `cost_observations` (cost book; see `claude/pricing/cost-book-lookup.md`), `curation_knowledge`, `feedback_events`, `agent_settings`, `prepress_reviews`, `customer_login_events`.
- **Ops Bus insert (required columns):** `agent_name`, `acting_user_id` (Austin's id), `quote_id` or `order_id`, `action`, `payload` (with `actor`), unique `idempotency_key`. The worker runs it within ~1 s; read `status`/`result` back. A missing column fails the whole SQL batch (claims in the same statement roll back too).
- **Public price ladders:** `sn_price_ladders` (+ `sn_price_map` for catalog key, tier, turnaround). Quick Ship raised UV = `pricing:essential-raised-spot-uv` (20pt soft touch, 4 business days); classic cards = `ladder:classic:*`.
- **Readable message text:** `regexp_replace(message,'<[^>]+>',' ','g')`.
- **Storage buckets:** `quote-attachments` (`anonymous/` folders for form uploads), `production-files`.

## Email, texts, calls
- **Email:** info@printpeppermint.com through Composio Gmail: `GMAIL_FETCH_EMAILS`, `GMAIL_FETCH_MESSAGE_BY_THREAD_ID`, `GMAIL_GET_ATTACHMENT`, `GMAIL_SEND_EMAIL`. Two Gmail accounts are connected, so pass `account` (`gmail_bulbar-obtest` or `gmail_havel-katik`). Attachments: `upload_local_file` in `COMPOSIO_REMOTE_WORKBENCH` gives an s3key, then pass `{name, mimetype, s3key}`.
- **Texts:** Google Voice 214-702-8404 on info@, sent in the built-in browser (voice.google.com). WhatsApp Business is not connected yet.
- **Calls and meetings:** hosted by info@ (`claude/policies/customer-calls-hosted-by-info.md`). The Google Calendar connector is Austin's personal calendar: free/busy only.
- **Call notes and transcripts:** the "Conversations sync" scheduled task files them onto quotes and orders.

## Vendors and production
- **Directory:** `/admin/vendors` (VENDOR-HUB-1, 251 vendors imported; live after Austin publishes). Until then: `claude/vendor-rfq/vendor-crm/00-status.md`.
- **Routing and release:** `claude/policies/vendor-release-and-proof.md`. 4over has no login (Francis keys orders by hand).
- **Rules:** `production-rules` (memory), `claude/rulebook/production-rulebook-v2.md`, `claude/house-spec/house-spec-v1.md`, `claude/policies/art-fidelity-and-distillation.md`.

## Making things
- **Renders:** Higgsfield `nano_banana_pro`; import reference photos with `media_import_url`. Every quote gets a true NB Pro render (Austin, 14 Oct). No masking: renders show the customer's real name, phone, email and address so they can proofread them (Austin's ruling, 14 Oct). No-art leads get a design on spec from their website/logo/details. If NB Pro reflows the layout, warp the exact flats onto the NB Pro scene locally and run an NB Pro material-only edit on that composite; QA every word at full res (NB Pro misspells small type often). A plain local composite is the fallback only. Known blocker: this chat environment's permission check sometimes refuses the upload of customer art to Higgsfield; Austin approves it when prompted. Worked example: QR-2026-1310, 14 Oct.
- **Attaching a local image to a quote or order:** `select agent_upload_ticket('quote', <quote_id>, '<name>.jpg', 'image/jpeg', 'quote-autopilot')` → `curl -X PUT -H 'Content-Type: image/jpeg' --data-binary @file '<upload_url>'` → returns `storage_path` (`messages/<id>/agent-…`) for `quote.send` `file_paths` and a signed URL for option `image_url`. Ticket lives ~15 min. (Used 10 Oct, QR-1366/1367/1368.)
- **Vectors:** Recraft. **Brand logo on every deliverable:** `claude/brand/pp_brand.py`.
- **Shared code libraries:** `claude/prepress/` (plates, preflight, colour), `claude/art-director/`. Promote reusable helpers there instead of leaving them in a job folder.

## Shared memory and coordination
- **Rules:** `claude/agent-ops/standing-overrides.md` (newest first), then the canonical policies in `claude/policies/`.
- **Side ideas, board posts, lessons:** a new file in `claude/command-center/inbox/` (`YYYY-MM-DD-<topic>.md`). The board run folds it in.
- **Asking Austin:** `/admin/agents` → Needs you.
- **Archive:** Drive "Peppermint Project Archive", root `1evL2TDwT9F6oL9Leegw7tgdkeWPdR1_n`; folder ids in `claude/ARCHIVE-INDEX.md`. When `project_search` misses, search Drive with `fullText contains '…'` before concluding something doesn't exist. Rules: `claude/HOUSEKEEPING-POLICY.md`.
- **Scheduled tasks:** `list_triggers` returns ~340 KB; save it and parse with python. Board 07/11/15/19/23 Berlin; housekeeper every 4 h (:46); Quote Autopilot hourly (:24); Orders Autopilot hourly (:54); Taskmaster every 2 h.

## People (roles only)
- **Francis:** orders, vendor acks and handoffs (Philippines). **Bailey:** account rep, proofing, taste grader (Lisbon). **Tom Everton and Aurora:** prepress designers. **Nicole @ Handy Bindery:** US fulfillment. **Hank:** China specialty production.
- Beatriz has left and Michael is inactive: don't route work to either.
