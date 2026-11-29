# Incident 2026-10-03 (afternoon): Saudi lead couldn't submit quote form (QR-2026-1268)

Customer: Nadia ("Nadiah Graphic Designer"), RMAD, nadiaalhammada@gmail.com, Arar, Saudi Arabia. Austin had been chatting with her and pointed her to a quote request.

## What happened
- Same root cause as the 03:00 UTC incident (claude/incidents/2026-10-03-upload-fix/00-status.md): the old `/quote` page (no file field, anon insert with `.select()` → always "could not submit").
- Her session (Windows/Chrome, 2560px, from chatgpt.com): /samples 14:15 → / → **/quote 14:17** → / 14:37 → **/quote 14:44:44** → /stationery → /notecards → notecard case studies 14:47. Both /quote views rendered the old page (page_views logs /quote; post-fix it logs /custom-quote).
- The UPL-1 fix (commit 6d8669fc) was built 03:58 UTC but not published until ~14:44 UTC, so ChatGPT traffic kept landing on the dead end for ~11 h.
- 14:43:50 she emailed info@ → ST-261003-032 → Inbox Agent converted to **QR-2026-1268** (14:45, 98%).
- She says a reference image was attached; none arrived (inbound_email_log attachment_count = 0; heuristic flag set). Not our pipeline — she didn't attach. Austin replied from Gmail 14:46 UTC asking for the artwork.
- No upload/submit failures were logged anywhere → we were blind to her failed attempts (gap QS-1 closes).

## Verified live (14:50 UTC)
- `/quote` and `/quote?…` → 301 → `/custom-quote` with params kept; new intake renders with file field (ZIP/AI/EPS/PSD etc.).
- Playwright end-to-end: brief + JPG → submit-quote 200 → QR-2026-1269 with file attached, original filename, success screen lists file. Test quote archived.

## New bug found during repro
- Quantity parser reads years: "500 pieces … needed by November 2026" → chip "Quantity 2,026", row quantity '1000-2500'. Also reads QR numbers.

## Repairs done
- QR-2026-1268: name "nadiaalhammada" → "Nadia", company RMAD; internal note telling Autopilot Austin already asked for art (no duplicate ask) and summarising her asks (carrier, transit, duties estimate, one physical prototype first).
- QR-2026-1269 (Claude test) archived.

## Prevention
- Lovable **QS-1** sent ~14:55 UTC (build, no publish): quantity parser fix + unit tests; `quote_submit_failed` ops_events beacon + staff alert on every intake surface; mailto fallback prefilled with their text; daily synthetic submit-quote check + digest line; route audit. Prompt text: below / in Lovable chat.
- Process lesson: customer-facing fixes to a live dead end should be published (or the broken route hot-redirected) the same hour, not batched with other unpublished work.

## Open
- [ ] Review QS-1 report, Austin publishes
- [ ] When Nadia sends artwork: design review → paper/foil recs → quote incl. KSA shipping (DHL/FedEx), duties estimate, prototype price
