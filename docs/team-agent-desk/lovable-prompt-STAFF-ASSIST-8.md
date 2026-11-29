# STAFF-ASSIST-8 · Download all as .zip (assistant chat + canvas)

BUILD only, do not publish. Front end plus at most one zero-cost assistant tool. No migration, no new edge function, no AI calls added. Queued behind STAFF-ASSIST-7. If 7 hasn't landed, skip the Inspect bits in §3 and say so. Depends on STAFF-ASSIST-6 (`CanvasBoard.tsx`, `staff_canvas_items`). If that's missing, stop and tell me.

## Why
Francis (order processing, Philippines, slow connection) is testing the floating assistant. It made print-ready files (PRFs) for 7 sets, and he had to click every file one by one to download them. He asked for one zip. Austin's standing rule: every daily task, for every role, should take as few clicks as possible and leave as little room for error as possible. So this is one press, the right files, clearly named, and nothing stale or missing.

## 0. Reuse, don't rebuild
The admin already has a tested zip helper from PRFILES (`downloadZip.ts` / the Print files card "Download all (.zip)"). It runs 3 fetches at a time with 3 retries each, shows progress, offers "Retry / Download without it", and works from any bucket. **Use that same helper and progress UI.** Don't add a second zip library. Store PDFs/PNGs/TIFFs uncompressed (STORE/level 0), because they're already compressed, and it's faster on weak machines.

## 1. Chat: a file bundle card
- When an assistant reply produces or lists **2 or more files**, render one **bundle card** instead of N separate download links. The card shows: "7 print-ready files · 38 MB", one primary button **Download all (.zip)**, and a collapsed "Show files" list. Expanding the list shows each file with its own download icon and preflight dot (green / amber / red).
- A single file keeps today's single Download button.
- If staff type things like "zip them", "download all" or "send me the files as a zip", the assistant answers with the bundle card for the files in the current conversation/record. Do this as a zero-cost tool (`bundle_files` that returns file ids + signed URLs + metadata). No extra model turn, and the zipping happens in the browser.

## 2. Canvas: download from the board
- Board header button: **Download print-ready (.zip)**. It zips the **latest version** of every print-ready tile (PDF/TIFF/plates) on this record's board. Its disabled state says why ("No print-ready files on this board yet").
- Multi-select: a checkbox appears on tile hover, Shift-click selects a range, and a long-press works on phones. A floating bar appears: "3 selected · **Download .zip** · Clear". Esc clears.
- Each tile's ⋯ menu keeps its single-file Download.

## 3. Inspect (only if STAFF-ASSIST-7 landed)
The version strip gets **Download this version** and **Download all versions (.zip)** (older versions go in `older-versions/`).

## 4. What's inside the zip (error-proofing)
- **Name:** `PP-2026-0862_print-ready_DRAFT_2026-10-21.zip`, or the QR number on a quote. Assistant output isn't released, so it's always `_DRAFT`, matching the existing PRFILES convention.
- **Folders:** one per set (`01_<set-name>/`, `02_<set-name>/` …) in board order. Keep generated file names exactly, including the foil code (e.g. `…_HF-MATTE-SILVER-123M_v03.pdf`).
- **Latest only by default.** Superseded versions are left out. A small "Include older versions" toggle (off) sits in the bundle card's ⋯.
- **README.txt** at the root, one line per file: set, side, plate/process, foil code, trim size in mm, version, preflight result, made by (assistant / staff name), created at. Header line: "DRAFT: made by the staff assistant. Check before publishing to a vendor." No prices, costs, margins or customer contact details.
- **Before the download, flag problems instead of hiding them.** If any file has an amber/red preflight or a low-ppi warning, show a one-line confirm: "2 files have warnings. **Download anyway** · Review". Duplicate names get a ` (2)` suffix, never an overwrite. A file that fails after retries is listed in the README as `MISSING` and named in the toast. Show the total size before starting, and block over 500 MB with a reason (same cap as the bulk zip).
- Progress shows in the card ("Zipping 4 of 7…"), and the chat stays usable while it runs.

## 5. One step further for orders: "Add to Print files"
On an **order** record, the bundle card has a secondary button: **Add all to Print files (draft)**. It registers every file through `file_clinic_register_version` (same lineage rule `<PP>:<SIDE>_<n>-<PROCESS>-<COLOUR>`), so they show on the order's Print files card and can go out with **Publish to vendor**. This ends download → re-upload. It never makes a version current, never publishes and never notifies a vendor or customer. It's disabled on quotes, with the reason shown. If the RPC can't register without making the version current, **skip §5 and tell me**. Don't change the RPC.

## 6. Mobile + slow connections
- On phones, use the share sheet / "Save to Files" after zipping (iOS Safari). Don't open a new tab.
- Keep the 3-at-a-time limit. If the tab is closed mid-zip, nothing half-written is saved.

## Firewall + don't touch
- Staff-only. The bundle card, zip and README never appear in the customer portal or customer emails, and the assistant never attaches a zip to a customer message. Source files never go to customers.
- Don't touch: customer portal, pricing, Stripe, the Anthropic relay, page-aware chips (STAFF-ASSIST-5 on hold), publish, `proof.upload`.
- New code uses `Shell`/`FormMeasure` for widths and `chunkedIn()` for any `.in()` list.

## Tests + smoke
- Tests: bundle card renders for ≥2 files and the single button for 1; latest-only selection across V1/V2/V3; README lines + `_DRAFT` name; duplicate-name suffix; warning confirm appears for an amber file; failed fetch → `MISSING` in README; 500 MB guard; multi-select bar; §5 disabled on a quote.
- Smoke: find the record whose board has the most assistant print-ready tiles (likely the 7-set test from today; else PP-0862). Download all from the chat card and from the board header, and report file count, zip name, folder list and the first 5 README lines. If §5 is built, add the files to Print files on a test order and confirm none became current. Report AI cost (expect $0).
- Add 2–3 plain lines to the "Assistant canvas" section of `docs/team-training-admin.md` and `src/data/training/admin.md`: "Several files? Press **Download all (.zip)**. On an order, **Add all to Print files** puts them straight on the order."

Run the full `bun run build` (all prebuild guards + vite build) and fix until it exits 0. Reply with: commit, files, tests, smoke results, AI cost, whether §3 and §5 were built, and a one-line rollback.
