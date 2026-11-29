# By the Way Bakery placemats for Seth & Helene Godin (round 26) · status 24 Oct 2026 ~14:40 UTC · LIVE + SCHEDULED

## Shipped 24 Oct
- **16:9 v3** (Austin: "I think it's cool", only note was the cyclist riding backwards). Fixed by reversing the storefront clip and ending the shot before the bike enters (`clips/v17r.mp4`, 0.2–4.2 s). 46.1 s, −14.3 LUFS, −1.4 dBFS.
- **9:16 v1**: hook-first. Opens on the long table, captions above a 1080×880 picture panel over a blurred fill, house fonts, no AI line, house end card. 39.8 s, −14.2 LUFS. Script `btw916.py`.
- **Case study LIVE:** https://www.printpeppermint.com/case-studies/die-cut-placemats-seth-godin-by-the-way-bakery
  - Row `6151a1da-a479-4690-842d-5685abc074fe`, published 2026-10-24, product_family `menus-programs`, cluster `story:die-cut-placemats`, technique `die-cut`, paper_ids empty (Astrobrights isn't in our paper library).
  - 18 sections (intro, film, Helene + bakery, 4 decisions with stills, About the paper, About the film, Make your own), 4 decisions, 7 FAQs, 12 keywords, 5 spec items.
  - Live check: HTTP 200; title "Die-Cut Placemats: Seth Godin × By the Way Bakery | Peppermint"; schema VideoObject, FAQPage (7), HowTo (4), Article, Breadcrumb. Firewall and AI-line grep clean.
  - Links out (all 200): btwbakery.com + /our-story, Forbes 2019, instagram.com/bythewaybakery, astrobrights.com colour range, seths.blog. Internal: /menus-programs, /business-cards/die-cut/custom-die-cut, /paper, /samples, custom quote, /book.
  - Copy guards held:
    - No use claimed ("made for Helene").
    - Helene: "General Counsel at Audible, where she and her team saw the company through its sale to Amazon".
    - No private emails quoted; the purple-and-orange line is attributed to Forbes.
    - No gsm claimed.
    - The storefront still isn't used on the page (generic shop, not hers).
- **Media:** CS-BTW-1 (Lovable storage only, 2 messages, 1.2 cr) → `ai-visualizer/portfolio/case-studies/seth-godin-btw-placemats/`, 13 files, SHA verified. The mount suffixed 4 names: `film_16x9-5.mp4`, `film_9x16-5.mp4`, `film_poster-9.jpg`, `cover_9x16-3.jpg`. Stills are graded frames from the clean clips.
- **Social, series btw-1, Fri 30 Oct 2026** (Friday = challah / Shabbat dinner tie-in). Copy: `social-copy.md`.

| When (UTC) | Channel | How | Ref |
|---|---|---|---|
| 13:00 | Instagram Reel, tags @bythewaybakery @sethgodin @astrobrights @neenahpaper, first comment with link + tags | social poster | publish_queue 33b655d8 |
| 13:00 | Pinterest video pin, board Hospitality & Brand Collateral Design 543106105003299127 | social poster | 635b053f |
| 13:00 | YouTube Short + 16:9 film | held to 30 Nov (YouTube lane) | e90e9d6c, 6d13382e |
| 13:30 | Facebook native video, Print Peppermint page | Page schedule, video 2180031929586057 | 24ce2b95 |
| 22:00 | TikTok, AI label on | Buffer 6adcbe1f0b5343d0708937c4 | 1c9327e3 |

- **Outreach drafts in info@ (held until the Reel is live AND Austin OKs the batch):**
  - Seth (sethgodin@gmail.com, never published): draft r-2490733301985311069. It shares the page, notes that Helene isn't shown, offers fixes and asks what the placemats were used for.
  - Astrobrights (contact.astrobrights@neenah.com): draft r4715767684513723963.
  - One-voice: there's no open order or quote for Seth (order 15349 closed Feb 2024).

## Spend
- Higgsfield: no new generations for v3, the 9:16 or the page. Round total stays 143 credits plus ~$0.45 ElevenLabs.
- Lovable: 1.2 credits.

## Facts (from Zendesk #199730 / Order 15349)
- Ordered by Seth Godin: consult booked 30 Dec 2023, paid 12 Jan 2024, shipped Feb 2024. Handled by Sunny; Austin caught the size mismatch on 25 Jan.
- 250 die-cut placemats, no ink, cut to Seth's file at 15.5 × 21.09 in (the first quote was 18.5 × 15.5).
- Neenah Astrobrights, 50 each of Eclipse Black, Blast-Off Blue, Gamma Green, Venus Violet and Orbit Orange. The weight that ran isn't recorded, so no gsm claim. A sample sheet went out first.
- Seth's files on Drive: job folder `15349_Seth_199730`; `placemat (1).pdf` 1c7bup5tSJY1BoWjfBT6iimcrvbJE3DFx.
- PRIVACY: never publish Seth's phone, personal email or address. Don't quote private emails without Austin's OK.

## Helene / bakery (research 24 Oct)
- About 22 years a lawyer (Columbia Records, Reader's Digest, NBC, Audible GC, Bloomberg). Opened By the Way Bakery in Hastings-on-Hudson in 2011: gluten-free, dairy-free, kosher-certified, made from scratch.
- Shops: UWS, UES, Greenwich (Hastings not re-verified). Products at Whole Foods.
- Handles: @bythewaybakery (IG/TikTok), facebook.com/bythewaybakery, @sethgodin, @astrobrights, @neenahpaper.

## Craft notes
- Lens: Past Lives (A24), 35mm, practical light, hands only. Edit `btwedit2.py`, supers `supers.py`, die-cut `diecut.py`, end card `claude/video/wm_end.py`.
- v2/v3 shot list and Higgsfield ids: see the 24 Oct ~13:35 version of this file (v11–v18 stills/clips, music m2 GTjBKgGoqgyX7y9qkEDX).

## Open with Austin
1. OK to send the two outreach drafts after Fri 30 Oct 13:00 UTC?
2. The long-table shot shows fictional guests' faces (flagged before; no objection so far).
3. What were the placemats used for? (The Seth draft asks.)

## Pending / Next
1. Fri 30 Oct after 13:30 UTC: confirm the IG / Pinterest / FB posts are live, then TikTok at 22:00. If the poster drops the collab, Austin can invite @bythewaybakery by hand in the IG app.
2. On Austin's OK: send both drafts and log them in `claude/outreach/film-outreach/00-status.md`.
3. Any reply or reshare goes in this file's Results. Thank-yous follow the one-voice rule.

## Results
(none yet)
