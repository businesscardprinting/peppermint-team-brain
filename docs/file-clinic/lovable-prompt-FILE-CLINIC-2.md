This message is one job: finish it in this turn and don't pick up other queued work. BUILD only: do NOT publish (Austin publishes). DB changes additive only, no foreign keys. **No new edge functions** (this project blocks them): every new server endpoint is a site route, like FILE-CLINIC-1's `/api/admin/file-clinic/*`. Do not grow the shared `AGENTS.md`; add rules to `src/lib/file-clinic/AGENTS.md` and a new `src/lib/vendor-alerts/AGENTS.md`. Test spend cap: $5 of Claude calls, and no real vendor emails (send test emails only to `studio-qa@printpeppermint.com`).

# Lovable Prompt: FILE-CLINIC-2: vendors always hear about print files, and the team can ask the AI engine (or a designer) for print-ready files and proof revisions

> **Context (7 Oct 2026).** Francis asked why Hank "didn't see the PRF files I dragged into the production ZIP". We traced it (code at commit 46d28f22 plus the DB):
> 1. **Publishing a package notifies nobody.** `packagePublish` in `src/lib/ops/orders.server.ts` only updates the status, supersedes the old package and logs `production_package_published`. The `ops_events('package_published')` row has no consumer. `orderPublishPrintPackage` returns `vendor_notified: true` without sending anything.
> 2. **Adding files never changes a published package.** Every drop creates a new **draft** version that the vendor can't see until someone presses Publish. The "Production files package" section is collapsed by default. Four drafts were never published (0723, 0671, 0673, 0567).
> 3. **Staff and agent production messages don't email the vendor**, and `file_urls` are never rendered, neither on the vendor job page nor in the admin production thread. Agents assigned Hank to PP-2026-0742 and 0708 with plates attached only as message links and no package. Hank's portal showed nothing and he wrote "No PRF" and "PRF link error".
> 4. If PRR review is blocking, `packagePublish` returns `{held_for_review:true}`, but the client still toasts "published — the vendor can see it now".
> 5. `notify-vendor` (assignment email) doesn't check the Resend response and doesn't log to `email_send_log`. There are zero vendor emails in the log.
> 6. The vendor package list hides `unclassified`/`spec_doc` files, and "Download all (N)" counts files it doesn't zip.
> 7. File Clinic vendor signed links last 1 hour (`SIGN_TTL = 3600`), so a tab left open goes dead.
>
> Austin also wants every teammate (Francis, Bailey, Tom, Aurora) to be able to **ask the AI engine directly** for print-ready files, a plate change or a proof revision, with "ask a designer" always available as the other choice. Today that loop runs through Austin's chat with Cowork, then a download, then WhatsApp. FILE-CLINIC-1 (built, unpublished) already has the Print files card, tickets, Claude chat, versions and the Plate Room queue. **This job extends it. Don't rebuild it.**

**Design quality directive:** Linear-calm, Figma-precise. Coral and neutral tokens only, no hex, no blue. The attached illustrations `01-flow.png` … `06-two-drop-zones.png` are the target UX. Match their hierarchy and copy, not pixel for pixel.

---

## Part 0: Verify first and report in your reply (don't stop to ask)
1. Re-confirm findings 1–7 above in the current code. If any is already fixed, say so and skip it.
2. Find the Resend sender used by site routes (Reply Responder, LC-8 or the inbox agent). Use the same key and the `info@mail.printpeppermint.com` sender, with reply-to `info@printpeppermint.com`. If site routes can't reach `RESEND_API_KEY`, say so and fall back to calling the existing `notify-vendor` edge function with a new `kind` field. That is an edit to an existing function, not a new one. Say whether it needs a redeploy.
3. Confirm FILE-CLINIC-1 tables, RPCs and the `plate_room_queue` view exist in the DB (they do: tickets, messages, `file_clinic_register_version`, `file_clinic_set_current`).

---

## Part A: Vendor alerts that can't be missed (`src/lib/vendor-alerts/`)

One server module, `vendorAlert({order_id, kind, package_id?, message_id?, actor})`. It is idempotent per (kind, order, package/message), called from the places below, and every send logs to `email_send_log` (template `vendor-<kind>`, recipient, status, error, metadata `{order_number, package_version, vendor_id}`), checking the Resend response.

| kind | When | Email subject / body |
|---|---|---|
| `files_published` | `packagePublish` succeeds, and `orderPublishPrintPackage` when `notify_vendor` is true (make that flag real) | "Print files ready · PP-… · vNN". Spec line from `vendor_assignments.final_specs` (or `agent_order_context` stripped of customer data), list of file names, button "Open job & download all" → `/vendor/order/PP-…`. If it supersedes vMM: "Use vNN. Discard vMM. If you already made plates or dies, reply before changing anything." |
| `message` | A staff or agent `production_messages` insert (not vendor-authored) | "Message on PP-…", with the message text, file chips as links to the job page (never raw storage URLs), and "Reply in the portal". **Debounce:** one email per order per 10 min; later messages in that window are bundled into it. |
| `assigned` | The existing assignment flow | Keep `notify-vendor`, but log it and check the response. **If the order has no published package**, add the line "Print files are on their way: you'll get a separate email when they're published." |
| `files_current_changed` | FILE-CLINIC-1 `makeCurrent` on an assigned order | Same as `files_published`, but only after the package is republished (see Part B6). Never send twice. |

Also:
- **Vendor bell:** insert an `admin_notifications` row with `recipient_id = vendor user` for each alert, and show a "New files · vNN" badge on the vendor job list and job page until the vendor opens the job.
- **Got it:** on the vendor job page, add a "✓ Got it" button per package version, writing `production_package_acks`. In admin, show "Hank opened v02 · 8 Oct 09:12" or "Not opened yet" on the package card and the Print files card. After 24 h with no ack on an assigned order, raise a stall alert of the existing kind (reuse the Concierge/stall alert table; don't add a new system).
- **Assign guard (staff):** in `OrderItemVendorTable`, if there's no published package, show "No published print files yet. <Vendor> will see an empty job." with **Publish first** / **Assign anyway**. Don't block.
- **Held-for-review toast:** when publish returns `held_for_review`, say "Held for prepress review: the vendor can't see it yet", and show the package as "Held" with the reviewer.
- **Render `file_urls`** as file chips (name, type icon, thumbnail for images/PDF page 1) on the vendor job page message panel **and** on the admin production thread (`OrderDetail.tsx` ~1809). Re-sign on click from the storage path parsed out of the stored URL (TTL 7 days for vendors). Never show the raw token URL. Expired or broken links must never surface as an error.
- **Vendor package list:** show every file. Unclassified and spec docs go under "Other files". "Download all" zips exactly what it counts. Raise File Clinic vendor `SIGN_TTL` to 7 days, re-signed on click.
- **Drop zone clarity:** the package drop zone says "Creates a draft. The vendor sees nothing until you press Publish." After a drop, open the section and scroll to the draft, with a coral **Publish** button that states the vendor's name: "Publish to Hank Team".

---

## Part B: "Request files or changes": the team asks the engine or a designer

Extend FILE-CLINIC-1 tickets. Additive columns on `file_clinic_tickets`:
```sql
alter table public.file_clinic_tickets add column if not exists kind text default 'question';      -- question | change | build_print_ready | proof_revision | proof_and_files
alter table public.file_clinic_tickets add column if not exists maker text default 'ai';           -- 'ai' | 'designer'
alter table public.file_clinic_tickets add column if not exists maker_user_id uuid;               -- the designer, when maker='designer'
alter table public.file_clinic_tickets add column if not exists priority text default 'normal';   -- normal | rush
alter table public.file_clinic_tickets add column if not exists source_refs jsonb default '[]';   -- [{type:'proof',id,version},{type:'file',id|bucket+path}]
alter table public.file_clinic_tickets add column if not exists result_proof_id uuid;             -- for proof revisions (draft proof)
```
Update `plate_room_queue` to include `kind`, `priority` (rush first, then oldest), `source_refs` with 7-day signed URLs, `maker`. Show only `maker='ai'` rows.

1. **Request sheet** (illustration 03). Open it from the Print files card header **"＋ Request files or changes"**, from the Proofs section **"Revise with AI or a designer"**, and from `/admin/file-clinic` **"New request"** (enter a PP-/QR- number). Fields:
   - What do you need? Segmented: **Print-ready files** · **Change a plate** · **Revise the proof** · **Proof + files**. Default to Print-ready files when there's an approved proof and no current print files, otherwise Change a plate.
   - Build from: chips pre-selected with the latest approved proof (or latest proof) and the customer's source files. The customer's own files come first.
   - Notes: plain English, optional.
   - Who makes it? **AI engine** (default) or **Designer** with a staff picker (`designer`/`admin` roles, showing "last active"). There is **always** a designer option.
   - Rush checkbox: priority `rush`, plus an `admin_notifications` row for Austin.
   - **Send request** creates the ticket (status `queued`), an internal order/quote note "🛠️ Request: <kind> · <maker> · by <name>", and:
     - AI: an `agent_inbox_notes` row to `plate-room`.
     - Designer: an `admin_notifications` row plus an email to that designer (Resend, logged) with the order link.
2. **Ticket chat** (FILE-CLINIC-1 ClinicChat) works for every kind. Before queueing, the Claude reply restates the job in one line and lists any assumption. Example: "Assuming the 250 digital set uses the same art as the letterpress, CMYK from the customer's values." Use Opus 5.5 via the registry, with the existing caps.
3. **Status and ETA chip** on the ticket and the card:
   - Queued · AI: "The AI engine picks this up at the next hourly run (:56)". Rush shows "Rush · Austin pinged".
   - Working, Ready to check, Done.
   - A designer ticket shows the designer's name and "assigned <time ago>".
4. **Proof revisions:** the engine or designer delivers a **draft** proof vN+1 as a `proofs` row with a draft/unsent status. Use the existing column if there is one; otherwise add `is_draft boolean default false` and make every customer-facing proof query exclude drafts. The draft shows on the Proofs tab with **Review & send to customer**, which uses the existing proof send flow unchanged. **The engine never sends anything to a customer.**
5. **Ready to check:** the result shows as new version chips with the Pressman summary from `build_notes` and Compare. Staff press **Make current**. `look_change` keeps the coral "new proof needed" banner from FILE-CLINIC-1.
6. **"Publish to vendor"** button on the Print files card (illustration 02, callout 2). It builds a production package from the **current** `files` versions (`category='print_file'`, `is_latest_version`) of the order. Copy or reference the storage objects, never move or delete them. It runs the existing PREPRESS-1 parser on the names, publishes through `packagePublish` (so Part A alerts fire), and supersedes the previous package. **This replaces download → zip → re-upload.** It's disabled with a reason when there's no vendor assignment ("Assign a vendor first"), when a ticket on the order is queued, working or ready (that matches the standing rule), or when `look_change` is waiting on re-approval.
7. **Card header states:** "Pressman ✓/⚠", "Not published to vendor" / "Published vNN to Hank · opened 09:12" / "Published · not opened". Make the card expanded by default on orders in `production`.
8. **Agents:** expose a new Ops Bus action `file_clinic.request` (same fields) so agents and Cowork can open requests. The Plate Room worker will be updated to handle the new kinds; this job only provides the queue.

---

## Part C: Training article (static markdown + images)

1. Save the six attached PNGs as `public/training/file-clinic/01-flow.png` … `06-two-drop-zones.png`.
2. Extend the training renderer (`src/pages/admin/Training.tsx`) to support `![alt](/path.png "caption")` images: full width up to 960 px, rounded 12 px, a caption below in tertiary text, and click to open a lightbox. Keep the existing `##`/`###` sectioning.
3. Add the article below as a new top-level section in `src/data/training/admin.md`, right after "Vendor/Fulfillment Portal", and link it from the Prepress doc with one line ("Print files: see Admin Operations → Print files, File Clinic & the AI engine"). Also show a "New" pill on that section in the training sidebar for 14 days. Paste the article text exactly, fixing only markdown that your renderer needs.

```markdown
## Print files, File Clinic & the AI engine

> **New (Oct 2026).** You can now ask the AI engine, or a designer, for print-ready files, plate fixes and proof revisions right from the order. Vendors are alerted automatically when files are published.

![How print files flow from approved proof to the vendor](/training/file-clinic/01-flow.png "From approved proof to the vendor's inbox, without downloading anything")

### The one rule to remember
**The vendor only sees files after Publish.** Dropping files into the package area creates a *draft*. If a vendor says "No PRF" or "I can't see the files", the package is still a draft or was never made. Open the order and press **Publish to vendor**.

### Where things live on the order page
![Print files card](/training/file-clinic/02-print-files-card.png "The Print files card on every order and quote")

1. **Request files or changes**: ask for print-ready files, a plate change or a proof revision.
2. **Publish to vendor**: turns the *current* versions into the production package and emails the vendor. Nothing to download or zip.
3. **Version chips**: the filled dot is what the vendor gets. Older versions are never deleted; open one and press **Make current** to roll back.
4. **Ask / flag**: ask Claude why a file looks the way it does.
5. **Compare**: side by side or slider, with a zoom loupe. Defects hide at 400%, so zoom in.

### Step by step: get print-ready files for an approved order
1. Open the order. Check the proof is approved (green on the Proofs tab).
2. On **Print files**, click **＋ Request files or changes** → **Print-ready files**.
3. Leave **Build from** as it is (approved proof + customer files) unless you know better. Add a note if anything is special.
4. **Who makes it?** Choose **AI engine** (ready within about an hour) or a **Designer** by name. Tick **Rush** only if it's truly urgent: it pings Austin.
5. **Send request.** The order gets an internal note and the ticket appears in **/admin/file-clinic**.
6. When the chip says **Ready to check**, open the plates, use **Compare** against the proof and zoom in.
7. Happy? Press **Make current** on each plate, then **Publish to vendor**.
8. Watch for **"Hank opened vNN"** on the card. No "Got it" within 24 h raises a nudge.

![Request sheet](/training/file-clinic/03-request-sheet.png "Ask the engine, or a designer")

### Step by step: something looks wrong
1. On the plate, click **Ask / flag** and ask in plain words: "Is the rough edge on purpose?", "Why is the email so small?"
2. Claude answers: **intentional** (it's in the customer's art or a deliberate choice), **known flag** (the Pressman noted it), or **defect**. It never guesses.
3. Want it changed? Say so ("open the spacing on the email line"). Claude writes the request. Press **Confirm & queue** and pick the AI engine or a designer.
4. If the customer would notice the change, the order shows **"New proof needed"**. Send them a new proof before anything prints.

![File Clinic ticket](/training/file-clinic/04-ticket.png "Ask why, then ask for a change")

### Step by step: revise a proof
1. On the Proofs tab, click **Revise with AI or a designer** and describe the change.
2. You get a **draft** proof vN+1. The customer sees nothing yet.
3. Check it, then press **Review & send to customer**. That's the normal proof send, in our voice.

### What the vendor sees
![Vendor view](/training/file-clinic/05-vendor-view.png "An email, a badge, and the files on the job page")
- An email when files are published, when a newer version replaces them, and when we post a production message.
- A **New files** badge on their job, **Download all (.zip)**, and a **Got it** button.
- Links in messages show as file chips that always open (no more "link error").

### Two drop zones, two jobs
![Two drop zones](/training/file-clinic/06-two-drop-zones.png "They do different things")
- **Production files package → Drop a package**: the whole set for the vendor. It creates a draft, so press **Publish**.
- **Print files card → plate tile**: one fixed version of one plate (a designer's upload). It becomes vNN, and asks what you changed.

### Use cases
| Situation | Do this |
|---|---|
| Proof approved, no print files yet | Request files → Print-ready files → AI engine |
| Vendor says "No PRF" | Order → Publish to vendor (or publish the draft package) |
| Files look rough, blurry or "traced" | Ask / flag → "is this on purpose?" → Confirm & queue |
| Customer wants a small text change after approval | Request → Proof + files → send the new proof → Make current → Publish |
| Designer is busy or offline | Pick AI engine. Designer is busy? AI. AI unsure? It asks you one question in the ticket |
| Vendor needs AI/EPS/DXF instead of PDF | Ask / flag → "export as AI for the vendor" |

### Best practices
- [ ] Always **Compare** at 400% before Make current.
- [ ] One request per job: say *what* and *why* in plain words; the engine handles the *how*.
- [ ] Never send source/vector files to customers. Customers get images (proofs) only.
- [ ] Never put customer names, prices or our costs in vendor messages. The system strips them, but don't type them.
- [ ] Don't zip and re-upload agent files by hand anymore. **Publish to vendor** does it.
- [ ] If a vendor hasn't pressed **Got it** in 24 h, message them in the portal; they get an email.

### Glossary
- **PRF / print-ready files**: the plates or press files the vendor prints from.
- **Plate**: one colour or finish layer (e.g. FRONT_1 letterpress PMS 2695 U).
- **Current version**: the one the vendor gets (filled dot).
- **Pressman**: the automatic preflight check (gaps, line widths, safety, no fonts/images).
- **AI engine / Plate Room**: the agent that builds and fixes files; it never talks to customers or vendors.
```

---

## Edge cases
1. An order with two vendors (letterpress to Hank, digital to the quick-ship line): **Publish to vendor** asks which plates go to which assigned vendor. Each vendor only ever sees its own plates.
2. A vendor opens the job from an old email after a newer version is published: the page shows a banner "A newer version (vNN) replaces this one".
3. Resend is down: the alert row goes to `email_send_log` with status `failed`, the bell still lands, and staff see "Vendor email failed: retry" on the card.
4. A request on a quote (pre-order): Print-ready files is disabled with "Available after payment". Revise the proof and Change a plate still work.
5. A designer request sits for more than 4 business hours: suggest "Switch to AI engine" on the ticket (one click, keeps the history).
6. Two requests of the same kind on the same order: the second shows "Another request is open" with a link (no hard block).
7. Mobile 390 px: the request sheet is a full-screen sheet, and chips wrap.
8. Never delete or overwrite `files` rows, storage objects, packages or proofs from this feature.

## Build sequence
1. Part 0 findings (in your reply).
2. Migration (columns, queue view update, `proofs.is_draft` only if needed), plus the `file_clinic.request` Ops action.
3. `src/lib/vendor-alerts/*` plus the hooks into publish, production messages, assignment and makeCurrent. Then the held-for-review toast, file chips and package list fixes.
4. Request sheet, ticket kinds, ETA chips, designer email, draft proofs, then **Publish to vendor** from current versions.
5. Training renderer images, the six PNGs and the article.
6. Tests. Use `is_test` rows and the QA inbox only:
   - (a) Publish a test package on a test order assigned to a QA vendor user → one `vendor-files_published` email to studio-qa@ is logged with a Resend id. Publishing again sends no duplicate.
   - (b) Three staff production messages within 10 min → exactly one email, with all three bundled.
   - (c) A production message with `file_urls` → chips render on the admin and vendor pages, and click re-signs.
   - (d) Held-for-review publish shows the "Held" toast, and no email is sent.
   - (e) Request sheet on PP-2026-0750 (real order, `is_test` ticket): AI → ticket queued, appears in `plate_room_queue` with `kind='build_print_ready'` and the source refs signed. Designer → notification + QA email. Then delete the test tickets (not files).
   - (f) **Publish to vendor** dry run on PP-2026-0750 (it has 3 current print files registered today): show which package would be built. Do **not** publish 0750 for real; it waits on the customer's type check.
   - (g) `/admin/training` renders the article with the 6 images and the lightbox at 1280 and 390 px.

Reply with: Part 0 findings, what's live on save vs needs a publish (or an edge redeploy), the test results, files changed, and credits used.

## Do NOT change
- Pricing, checkout, the customer portal, Studio, the storefront and auth.
- How proofs are approved, or the customer proof email (only add draft proofs that customers never see).
- The `production_packages` parser and the supersede logic. Only call them.
- Existing storage objects and bucket policies.
- The shared `AGENTS.md`.

## Future (NOT now)
- A server-side Plate Room: a site route that runs the build with the Anthropic API code-execution tool and the Files API, so "Ready to check" arrives in minutes instead of at the next hourly run.
- Customer-side "request a change on my proof" in the same chat.
- WhatsApp alerts to vendors and staff once the WhatsApp Business line is live.
