# Incident 2026-10-03: customer couldn't upload files (ST-261003-002 / QR-2026-1258)

Owner: Cowork (Austin's request, 2026-10-03 ~02:40 UTC). Customer: Romell Rodriguez, CEO, Global One Financial Group (Miami), rri@globalonefinancialgroup.com.

## 2026-10-04 06:10 UTC — RESOLVED ON LIVE (UPL-1c + UPL-1d published overnight)
- Live check (iPhone 14 profile, Playwright): **no "Trouble uploading?" line** on home or /studio. Every customer file input has **no `accept` filter** (nothing greyed out in pickers).
- Live matrix, all PASS: home brief, /studio, /custom-quote × PNG 3 MB, PDF, ZIP, TXT, .pages, HEIC, AI, 40 MB PDF. Studio shows "Kept for production" for ZIP/TXT/PAGES/40 MB PDF (no rejections); real JPG logo → "Ready". upload_audit_log: home-brief 8/8 success, custom-quote 10/10 success, studio 8/8 transferred (4 synthetic test files logged `studio_preview_skipped` = vision couldn't read fake content; original still transferred).
- Real-customer failures since 22:45 UTC Oct 3: **0**. Only failures logged were Lovable's own `.exe`/`.html` blocked-type tests (correct behaviour).
- **UPL-1d** (commit `78c5d41b`, 12 credits): one contract everywhere, blocklist + 250 MB only, Studio/home keep unpreviewable files as originals and attach them on handoff, HEIC fallback, picker-empty logging, error-state-only email line.
- **Christine root cause (QR-1287):** the quote page only showed "Add files" when the URL had a link token AND status was new/quoted. She was signed in without a token → no upload box at all → zero log rows. Now shown on every open status for token OR signed-in owner; logged as `customer:quote-page`.
- **Remaining follow-ups (not blocking):** (1) signed-out visitor without token sees the box but sending returns "Quote unavailable" with no sign-in hint; (2) live chat upload is single-shot (not resumable) → very large files (hundreds of MB) may fail there; (3) Studio's own logo step still 25 MB/image-only (rejected files are kept for production, so not a blocker); (4) Lovable's matrix not run on Android/Safari, Fast 3G + network drop, 200 MB PDF, PSD/TIF/INDD, portal thread, chat.

## 2026-10-03 evening timeline (condensed)
- 20:55 UTC Austin: 2nd/3rd customer (Christine Mendez, QR-2026-1287, iPhone, Google Ads) says "upload isn't working". Rule restated: **every customer upload surface accepts every file except malicious ones; large files allowed; no always-visible email fallback line.**
- Not server load: her iPhone PNGs uploaded fine via /custom-quote (~1.8 s) and live chat. Live repro found home brief + /studio rejecting ZIP/TXT/.pages/HEIC/>25 MB, and the always-visible UPL-1b line live.
- 21:00 UTC UPL-1d sent (umsg_01m41sm3w2eq8b67f67ehtc6pa). Sat at Lovable queue position 29 → 23 for hours (the real cost of parallel jobs: urgent fixes wait in the queue). UPL-1c (line removal, `9415cba68`) built 20:44–21:30.
- QR-1287 internal note added with her verbatim chat spec for the Quote Autopilot.

## Fallback-line rule (Austin, 18:28 UTC; restated 20:55 and 21:30 UTC)
- No always-visible "Trouble uploading?" text in the homepage hero or any conversational composer (Studio, Gus, Quote2 composer, portal threads). Help appears only in the error state.
- Dedicated file-intake zones may keep one quiet footnote framed as a capability ("Very large files? Send a WeTransfer or Google Drive link to info@…").
- The real fix is uploads that work, proven by the regression matrix.

## What happened (original incident, Oct 3 early UTC)
- 00:32:49 UTC: one page view on **/quote** (Edge/Windows desktop, utm_source=chatgpt.com). 00:38 he emailed info@: "upload/form is not allowing me to complete the submission".
- **/quote (src/pages/Quote.tsx) was a dead end:** no file field, logged-out submits always failed (anon INSERT + `.select().single()` without SELECT policy). Lifetime 60 views / 0 quotes.
- Inbox Agent converted the email to QR-2026-1258 (00:40). Quote Autopilot sent the quote at 02:29 UTC ($575 / $775 / $1,150; 48pt +$95/+$130/+$190).

## Wider leaks found (audit + live Playwright repro, desktop + iPhone)
- /custom-quote: no .zip, EPS/PSD/INDD/CDR silently dropped, orphaned originals, silent failures, lost filenames, 1 h anon token, 10-file 400, misleading errors.
- /studio + homepage brief: ZIP/TIF/PSD rejected, >25 MB rejected, >5 files cut, homepage silent drops.
- /contact: no ZIP/TIF, 20 MB cap.
- Zero anonymous uploads were ever logged → we were blind.
- 6 other customers complained about uploads in 60 days: QR-2026-0700, QR-2026-0805, ST-260917-045, QR-2026-1130, ST-260921-026, QR-2026-1138.
- Separate Studio bug: server voice transcription (sn_talk_result) 501 on 6/6 calls in 30 days.
- Storage buckets were not the blocker; the blocks were all in site code.

## Fix history
- UPL-1 (03:20 UTC Oct 3, commit 970b57185): shared print-file contract, /quote → /custom-quote, submit-quote fixes, contact direct-to-storage, monitoring. Published, verified 15:12 UTC.
- UPL-1b (3836e69): always-visible info@ line — REJECTED by Austin ("flag of immaturity"); went live with publish #2.
- UPL-1c (`9415cba68`): line removed, error-state help only. Live by 06:00 UTC Oct 4.
- UPL-1d (`78c5d41b`): accept-everything contract on every surface + quote-page fix + logging. Live by 06:00 UTC Oct 4.
- Test quotes archived: QR-1259/1260/1263–1265; ST-261003-008/009 solved.

## Customer / quote
- Internal note on QR-2026-1258 tells Autopilot to leave his file reply to Cowork (Austin wants to see the design before final pricing).
- Pricing review: keep $575 / $775 / $1,150. Concession floor if he pushes: ~$525/$695/$1,050. Biggest risk is timing (ACA open enrollment Nov 1), not price.

## Open
- [x] UPL-1, UPL-1c, UPL-1d live; live iPhone matrix passed 06:10 UTC Oct 4.
- [x] Follow-up to Romell sent 12:10 UTC Oct 3.
- [ ] UPL-1e (optional): signed-out quote-page message, resumable chat uploads, Studio logo-step limit, full Android/Safari/Fast-3G/200 MB matrix.
- [ ] When Romell's files arrive: design review, prepress QC, render, final quote, report to Austin.

## Check-ins
- 2026-10-03 23:31 UTC: no reply from Romell yet. Under the one-voice protocol this watcher is handoff-only (Quote Autopilot owns QR-1258). Next check-in trig_01PpTUPM8Ucs65aCTKPmMWnE at 2026-10-04 13:00 UTC; stops after 10-10.
- Upload-fix monitor checks ended 06:10 UTC Oct 4 (resolved). Test scripts: /tmp/claude-0/pw/idle.js, matrix.js (session-local).
