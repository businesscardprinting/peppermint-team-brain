# Standing override 2026-10-07 (evening): vendors must see print files; the team can ask the AI engine directly

Source: Austin in Cowork, 7 Oct 2026 ~16:00 UTC, after Francis asked why Hank "didn't see the PRF files I dragged into the production ZIP" and whether PP-2026-0750's files were ready. Wins over older playbooks where they conflict.

## 1. Print files reach the vendor only through a PUBLISHED package (all agents and staff)
- Root cause (verified in code at 46d28f22 and in the DB): dropping files creates a **draft** package; the vendor portal shows only published packages; publishing sent **no** email or bell; `production_messages.file_urls` are never rendered on the vendor page. PP-2026-0742 and 0708 were assigned to Hank with plates only as message links → "No PRF" / "PRF link error".
- Rule: **never assign a vendor, or tell a vendor "files attached", without a published package** for that order. Agents: the vendor.assign guard already refuses without a package; Cowork chats doing manual assigns must publish (or have Francis publish) first.
- Until FILE-CLINIC-2 is published, after any publish, post a short production message to the vendor ("Print files vNN are published on PP-…, please download from the job page") — that is the only alert they get.
- PP-2026-0742 and 0708 still have no package (as of 16:30 UTC 7 Oct): Francis to package + publish from the agent plates in the internal notes.

## 2. Teammates can request files from the AI engine or a designer
- Any staff member can open a File Clinic request on an order/quote: print-ready files, change a plate, revise the proof, or proof + files; maker = **AI engine** (Plate Room worker, now hourly at :56) or a **named designer**. A designer option always exists.
- The engine never sends anything to customers or vendors, never makes a version current, never publishes. Proof revisions are **draft** proofs that staff review and send.
- Lovable job FILE-CLINIC-2 (`umsg_01m4bkg14rftm9mnf9qk029p90`, 7 Oct, build only) adds the request sheet, vendor alerts (publish / supersede / messages / assignment, logged), "Got it" acks, file chips, **Publish to vendor** from current versions, and the training article.
- Until it ships: staff ask in Cowork or post an `agent_inbox_notes` row to `plate-room` / open a File Clinic ticket (FILE-CLINIC-1 UI after publish).

## 3. Agent-built files must be registered, not only attached
Every agent-built plate is registered in `files` via `file_clinic_register_version` (lineage `<PP>:<SIDE>_<n>-<PROCESS>-<COLOUR>`), so it shows on the Print files card and can become a package without download/zip/re-upload. (First done for 0750 on 7 Oct.)
