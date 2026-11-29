# Content roadmap (Zendesk archive → films, pages, socials) · 00-status

Owner: the "Content Desk" chat (Austin, 3 Nov 2026), which picked up `claude/kickoff/social-content-engine-v2-kickoff.md`. This chat owns the PLAN and the film queue. Each film runs in its own chat. The Instagram publisher stays the only IG poster, and the Pinterest chat owns Pinterest posting.

**Roadmap artifact:** https://claude.ai/artifact/YW4bCrkkZRfU5pdzpxdczX ("Archive Content Roadmap", v3). It has the ranked films, carousels (with category fill), a 13-week calendar (9 Nov 2026 to 7 Feb 2027), a business-card tab, channel status and the production model.
**Rules:** `claude/agent-ops/override-2026-11-03-content-design-bar-and-approvals.md` (approvals held, design bar, squeeze every project, order of work).

## How to start a film
- Films 1–3: `Read claude/content-roadmap/films/<decathlon|blocks-nutrition|welcome-stranger-hotels>-kickoff.md and start.`
- Everything else: `Read claude/content-roadmap/films/queue.md and make film Q<n>.`
  - Q1–Q23 are the remaining roadmap films in calendar order.
  - Q24 is CForce (NDA hold).
  - Q25 is the Ritz-Carlton Lunar New Year film.
  - Q26–27 are category fill (Perlage Champagnes, Grant Style).
- Carousels: `claude/content-roadmap/carousel-feed.md` feeds the Thursday Instagram run (the runbook was updated 3 Nov).

## How it was built (3 Nov)
- **Source:** the Zendesk archive, now at `~/Desktop/AI EXPERIMENTS/Zendesk Archive/` (no longer Downloads).
- **Pipeline:** 222,490 tickets → 98,433 customer tickets → 13,780 account×product candidates.
  - A brand check rated 3,130 domains.
  - 8 agents read 279 accounts: 29 FILM (27 after dedupe), 57 CAROUSEL, 117 PIN, 76 SKIP.
- **Category fill (design over fame):** 3 more agents viewed the proof and photo images of 105 Zendesk sticker, label, wedding, invitation and menu jobs, plus recent platform orders.
  - 2 films, 9 carousels, and 8 platform orders marked "verify first".
  - Proofs in the private `proofs` bucket can't be opened from Cowork, so a film chat rates them from the admin.
  - Wedding and menu jobs in Zendesk were mostly unconverted quotes or other people's reference work.
- **Mac files:** `_work/content_mining/` holds `mine.py`, `analyze.py`, `shortlist.py`, `brief.py`, `fill.py`, `candidates_all.json`, `brand_all.tsv`, `review_cards_2026-11-03.jsonl`, `design_review_*.jsonl` and `roadmap_data_2026-11-03.json`. All internal: PII and vendor names.
- **Mix:** existing pages are 57% business cards. The 13-week plan is 18 of 63 scheduled pieces (29%).

## Tooling verified 3 Nov
- **YouTube:** Composio and Buffer are both on the real @printpeppermint (UCqxBCD0mtLH5CjIlonwStlw). Austin reconnected Composio.
- **LinkedIn:** Composio `linkedin_wedder-erian` (Austin's personal profile). Company-page posting is untested.
- **Instagram:** Composio, the publisher posts daily at 14:03 UTC (posted 1 and 2 Nov), and the queue is ready through 8 Nov.
- **Creatomate:** connected (`creatomate_statue-patu`). A test 12 s 9:16 render (8 credits) matched our ffmpeg cut, and its first render dropped the hook text (font fallback, needs a fonts entry). Recommendation to Austin: cancel; keep the ffmpeg scripts.

## Decisions (Austin, 3 Nov)
- Films 1–3: go, approval already held. Two films a week, bulk OK.
- LinkedIn connected. IG publisher was already on.
- Creatomate: Austin cancels if Claude is confident (recommended: cancel).

## Shipped
- 3 Nov: mining, reviews, roadmap v1–v3, kickoffs for films 1–3, queue.md (27 entries), carousel-feed.md (39 slots), IG runbook pointer, override file, Needs-you card 9c4c56d4 closed.

## Next
1. Austin opens the film 1 chat (Decathlon). Films 2–3 can run in parallel chats.
2. Thu 5 Nov: the IG weekly run builds next week's carousels from the feed.
3. Then the other 279 reviewed accounts, then hand-picks from the 13,800 projects (Austin's order).
4. Idea: a LinkedIn profile refresh for Austin (separate chat).
