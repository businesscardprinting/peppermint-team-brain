# Zendesk archive · 00-status

Lane owner: zendesk-archive chat (Austin, kicked off 24 Oct 2026). Plan: `claude/zendesk-archive/KICKOFF.md`. Earlier plans: Drive `1eKkWMeyml4YDSzIs46YoyQJDGXC7koer` (00-plan) and `1ktflz6-wNf5gCAnrzxlMlzzvXFcwEDBI` (mining plan).

## Account facts (API, 24 Oct)
- Plan **Zendesk Team**, 6 agents, self-service, PayPal. **Term end 11 Nov 2026**. Account created 21 Dec 2013, time zone Central.
- API limits: 200 req/min standard, 10/min incremental exports. Attachment downloads (file storage) are not API-throttled.
- Ticket channels: email 155k · api 23k (Zapier order tickets) · chat 21.7k · web 15.7k · voice 6.9k · facebook 119. Peak years 2016–17 and 2020 (~26–27k tickets); 2024–26 ~8–9k a year.

## Austin decisions
- 24 Oct: **Storage = local first** (`~/Downloads/Zendesk Archive/`). Upload (Drive / R2 / our DB) is decided after analysis.
- 24 Oct: **Attachments are training assets** for the prepress designer, print-ready file creator, quoting and order agents. Organise, link to tickets and customers, make searchable.
- OPEN: monthly or annual billing (11 Nov renewal). Text archive is verified (below), so cancelling is safe once attachments finish and a delta top-up has run.
- OPEN: P3 budget (transcription + mining). Default: nothing runs until he OKs a quote.

## Call recordings: DONE
- `~/Downloads/Zendesk Call Recordings/` (5.8 GB) + `index.csv`. 5,664 saved (~480 h), 1,550 already purged by Zendesk, 35 without audio.

## P1 · Raw extraction: text DONE and VERIFIED (24 Oct 16:10 UTC); attachments RUNNING
- Done: config (CSAT 42,217 · macros 317 · HC 70 · fields, views, triggers, automations…), orgs 892, users 57,377 + 51,526 identities, tickets 222,490, ticket events 1,215,856 → **680,788 comments**, latest 24 Oct 2026.
- **Verification:** all 222,490 tickets match Zendesk's own comment count exactly (no mop-up needed: the "skipped" comments arrived later in the stream). **20/20 random tickets identical to live Zendesk** (comment ids, text, attachment ids, incl. a 47-comment thread).
- **Attachments:** 99,280 files, 68.5 GB, on 32,448 tickets (the sizing table's 35,604 "has attachment" likely counts voice recordings too). Austin did NOT switch to run_all, so the old run's attachment stage is downloading **oldest first at ~2.2 files/s (~12 h; 4,000 done at 16:10 UTC)**. Switching (Ctrl-C, then `caffeinate -i python3 ~/Downloads/"Zendesk Archive"/_work/run_all.py`) skips saved files and runs ~4× faster, newest first. Either path is resumable.
- GOTCHA: file storage blocks Python's default user agent (Cloudflare 1010); send a browser UA.

## P2 · Searchable archive: BUILT
- `~/Downloads/Zendesk Archive/zendesk.db` (2.1 GB, SQLite + FTS5; stats in `zendesk.db.stats.json`). Tables: tickets, users, identities, organizations, comments (+ full text), attachments, csat, macros, hc_articles, calls, staff_ids, vendor_ids, attachment_catalog (+ full text). Built in the VM (`~/zdb/zendesk.db`) and copied, because SQLite can't write on the Mac shared folder from Cowork's shell. **Read with `file:zendesk.db?immutable=1`.**
- Lookup tool `_work/zd.py`: `who <email|phone|name|company>`, `search "<words>"`, `ticket <id>`. INTERNAL ONLY.
- **Attachment catalog (`_work/catalog.py`), full data:** canonical store `raw/attachments/<ticket_id>/<attachment_id>-<name>`; `attachments_catalog.csv`; purposes: customer_art 31,741 · proof 20,248 · customer_image 11,531 · print_file 5,400 · vendor_file 2,725 · customer_photo 2,571 · screenshot 1,290 · noise 19,057. 388 staff ids, 15 vendor ids.
- **Training sets `datasets/`:** prepress_jobs 1,684 · quote_threads 10,192 · qc_cases 1,516 (candidates, ~2/3 precise) · vendor_exchanges 1,627. README covers PII and the firewall.
- Browse shortcut folders (`browse/by-customer/`, `browse/by-purpose/<purpose>/<year>/`) and local paths + sha256 in the DB are added once downloads finish (final pass).

## Still to do
1. Final pass when downloads finish (check scheduled 24 Oct 20:13 UTC, `trig_01Cv7e762oqtXGxvZ6prQoA1`; it re-schedules itself at the ETA): `build_index.py --finish` (manifest → local paths), `catalog.py` with links, copy DB, report saved/missing.
2. Delta top-up right before cancelling (`resume` URLs in state.json).
3. Optional next builds: PDF/AI text extraction into `attachments_fts` (pdftotext in the VM); local image-similarity search ("jobs like this one"); joins to legacy `SP-` orders (Drive 00-plan); platform load (ZD-1/ZD-2) after the upload decision.

## P3 · Intelligence harvest
Rule 12: quote model, volume and cost before running. Ideas: chat reply 24 Oct + inbox note `claude/command-center/inbox/2026-10-24-zendesk-archive-p1.md`. Transcription: 480 h of saved audio (local Whisper vs ElevenLabs Scribe). QC candidates refined with a cheap model.
