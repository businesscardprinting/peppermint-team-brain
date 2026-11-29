# Film 1 · Decathlon / Kipsta: 2,008 Golden Tickets (00-status) · LIVE + SCHEDULED (3 Nov 2026, ~18:15 UTC)

Owner: this film chat (started 3 Nov 2026 from `claude/content-roadmap/films/decathlon-kickoff.md`). Content Desk owns the queue (`claude/content-roadmap/00-status.md`). No other chat builds this film.

## Austin's verdicts (3 Nov, this chat)
1. **Quote Andy on the page and in the film: yes** ("I have his approval").
2. **Lens: Amélie-style French storybook** (Austin: the Amélie director as "the Wes Anderson of France", more shareable, the Decathlon team may reshare). This overrides the real-client realism default for this film. Prompts use craft words only (saturated emerald and gold, deep red accents, warm tungsten, slightly wide lens, whimsical Paris interiors).
3. **Tag and hashtag every subject** so they reshare: Decathlon, Kipsta, Rockrider, plus #Decathlon #Kipsta #Barrio #Rockrider.
4. **v1 approved as "perfect"; the only fix was fonts.** Supers use the website's fonts (PP Kyoto / PP Air Mono). Austin kept the temp music and the v2 nits ("It's fine, leave it in"). Standing rule: `claude/agent-ops/override-2026-11-03-video-supers-site-fonts.md`.
5. **v1b "great": build the page with re-shot stills, cut the verticals, post on every connected channel** ("a super big project, so it should be shared across all our channels").

## Shipped 3 Nov (evening)
- **Case study LIVE:** https://www.printpeppermint.com/case-studies/kipsta-decathlon-nft-golden-ticket-holographic-hang-tags
  - Row `fe01f096-7bb4-4d42-8bf7-0a30a49bf7b0`, published 2026-11-03, product_family `hang-tags`, cluster `story:nft-golden-ticket-hang-tags`, techniques foil / foil-holographic / rounded-corner / direct-print, not featured. Builder script `csrow.py` (Mac tools folder).
  - 18 sections (intro, film, hero, Andy's quote, 4 decisions with stills, 220 ambassador cards, Rockrider chapter + still, Ford coda, About the film, Make your own), 4 decisions, 7 FAQs, 13 keywords, 7 spec items.
  - Live check 18:10 UTC: HTTP 200; title "Holographic NFT Hang Tags: Kipsta × Decathlon | Peppermint"; JSON-LD Organization, Article, HowTo, BreadcrumbList, FAQPage, VideoObject, ImageObject. Firewall and AI-line grep clean.
  - Links out: kipsta.com, The Retail Bulletin article on the drop (Séan Garnier designed the shoes; Tezos; Golden Ticket). Internal: /hang-tags, /business-cards/plastic/custom-plastic, /business-cards/foil/holographic, /samples, custom quote (product=hang-tags), /book.
  - Copy guards: first names only for Andy and Alexandre; no emails; no vendor or production location; "every QR code on this page has been replaced, so none of them scan" (Andy's 2022 condition).
- **Re-shot stills (nano_banana_pro, refs = QR-safe real photos + card flats + film world plates):**
  - Kipsta front + back on baize (21d94731, hero).
  - Rockrider pair on a workshop bench (fda16425).
  - Holo frame macro (4787750b; the first try 2b1d3898 put the hole in the wrong place, so it wasn't used).
  - Half-scratched QR (636995e8).
  - Tag on a Barrio shoe (514c5c03).
  - Fanned 2,008 (82dbf0d4; the gold ball chains were desaturated to steel).
  - All 7 stills, the poster and the cover decode empty with WeChat QR, and so do 80 sampled frames of the 9:16. Control: the original customer photo dec01 DOES decode (kipsta.com/nft?serial=…), so never publish the raw photos.
- **9:16 cut:** `decathlon_9x16.mp4`, 40.45 s, same timeline and audio as v1b. Captions in Kyoto / Air Mono above a 1080×1000 picture panel over a blurred fill, per-shot crop centres, native vertical end card. Script `dec916.py` (reads `video_clean.mp4`, which `decedit.py` writes when `CLEAN=1`).
- **Media:** CS-DEC-1 (Lovable storage only, 2.2 cr) → `ai-visualizer/portfolio/case-studies/decathlon-kipsta-golden-tickets/`, 10 files, SHA verified, names exact. Files: `dec-film-16x9.mp4`, `dec-film-9x16.mp4`, `dec-film-poster.jpg`, `dec-cover-9x16.jpg`, plus the 6 `dec-*-1600.webp` stills.
  - GOTCHA: the MP4s first served as `application/octet-stream`. The metadata is fixed, but the edge cache still showed octet-stream at 18:10. If the IG Reel fails on Thursday, this is the first suspect.

## Social, series dec-1 (handles verified 3 Nov)
Handles: @decathlon, @decathlon_football (Kipsta's football account), @rockrider_bikes (now "DECATHLON | Outdoor Cycling"), and @seanfreestyle (Séan Garnier, designer of the Barrio shoes, 5M followers).

| When (UTC) | Channel | How | Ref |
|---|---|---|---|
| Thu 5 Nov 13:00 | Instagram Reel. Tags @decathlon_football @seanfreestyle @decathlon @rockrider_bikes, 5 hashtags, first comment with link + tags, `collaborators: [decathlon_football]` | social poster (13:07 run) | publish_queue 9cad3d4e |
| Thu 5 Nov 13:00 | Pinterest video pin, board Labels, Hang Tags & Product Packaging 543106105003299129 | social poster | 87191070 |
| Thu 5 Nov 13:30 | Facebook native video, Print Peppermint page | Page schedule, video 1100851832772338 (post 1644593742446250_1782833850518495, confirmed in the scheduled list) | 73be51bd |
| Thu 5 Nov 15:00 | LinkedIn, Austin's personal profile (Composio has no org scope and no LinkedIn scheduling) | one-off reminder to this session `trig_01AncrH8geBxyvZn88QpgoGn`; it also checks IG and FB went live | de8fde0b |
| Thu 5 Nov 22:00 | TikTok, AI toggle on (AI voiceover) | Buffer 6aea22f24132b75c1ecb11f5 | 32ac986c |
| Fri 6 Nov 15:00 | YouTube Short, real @printpeppermint channel; doubles as the YouTube lane's Buffer test | Buffer 6aea22f324384d40185515db | ce687c5d |
| Sat 7 Nov 13:00 | Pinterest image pin (front + back) | social poster | d6796695 |
| Mon 9 Nov 13:00 | Pinterest image pin (scratch-off reveal) | social poster | 0a12b61d |
| held to 30 Nov | YouTube 16:9 film: Buffer rejects non-vertical video, so it waits for the YouTube lane's own-Google-app fix | YouTube lane | 4f1564be |

- **Not covered:** X, Threads and the Print Peppermint LinkedIn company page aren't connected. Buffer's free plan has one channel slot left (3 max); Composio LinkedIn lacks org scopes.

## Spend
- Higgsfield: v1 56.9 credits. Page stills 32 credits (3,643.92 → 3,611.92). 88.9 credits in all.
- Lovable: 2.2 credits. ElevenLabs: 0.
- LinkedIn reminder: one session turn on Thursday (about $0.50–1, one-off).

## Permission
- Approval held (override-2026-11-03-content-design-bar-and-approvals #1), and Austin confirmed Andy's approval for the quote. No consent email needed.
- Andy's 2022 condition still applies: never show a QR code that scans. See the decode checks above.
- One-voice check 3 Nov: no Decathlon/btwin/Kipsta rows on the platform, and no business threads in info@ for 2 years.

## Verified facts (customer-safe)
**Chapter 1: Kipsta "NFT Golden Ticket" (Orders 14012 + 14013, t171807, Feb–Mar 2022)**
- Andy Gallego, Kipsta (Decathlon's football brand). Limited drop of Kipsta Barrio shoes, designed with Séan Garnier (press: The Retail Bulletin, 27 Apr 2022; NFTs on Tezos).
- One card per pair on 2,008 pairs, attached by hand in Decathlon's French warehouse on 10 Mar 2022. Each card claims one NFT (claim before 18.06.2022).
- Card: 85.6 × 54 mm (credit-card size, portrait), 0.76 mm rigid PVC, glossy, rounded corners, hole top centre.
- Front: BARRIO / KIPSTA, shoe photo, DECATHLON NFT; rainbow holographic foil on the frame and the triangle.
- Back: deep blue "NFT GOLDEN TICKET · CLAIM YOUR NFT BEFORE 18.06.2022", holographic frame, QR in a white box, SERIAL NUMBER.
- Variable data printed digitally after the foil:
  - QR 25 × 25 mm in a 29 × 29 mm white box, under a 27 × 27 mm scratch-off.
  - Serial under scratch-off, with its ends showing.
  - A small sequential check number, so all 2,008 could be counted.
- Foil edging dropped on purpose. Stainless ball chain 2.4 × 120 mm, packed loose.
- +220 "Ambassadeur" cards with "Golden Ticket" in gold ink. Total 2,228.
- Andy, 10 Mar 2022: "They are awesome!!! Very great job." (approved for use). Dec 2022: "the project was a success".

**Chapter 2: Rockrider 30 years (Order 14690, t181060, Aug–Sep 2022)**
- Alexandre Voisine (Rockrider design lead) found us through Andy's card.
- 60 jersey cards ("NFT 30 years contest", chain for the zipper pull) + 1,000 "Rockrider community" cards (49.6 × 85 mm art, no chain).
- Proof approved 5 Aug, arrived 7 Sep. Alexandre: "It's perfect".

**Chapter 3: Rockrider × Ford France (Order 14826, t193468, Jun 2023)**
- 120 hang cards numbered 1–120 in Decathlon's own bold font, white plastic, PANTONE 294 C, holographic foil, numbers in white ink, chain.

## Firewall (never in film, page or captions)
Vendor/factory names (incl. the original attachment file names), production country/city, freight route, carrier detail, prices, "laser PVC", broker. Real QR codes and serials. The late second shipment.

## Film record
- **v1b (current 16:9):** `decathlon_v1b_16x9.mp4`, 40.45 s, 8 Mbps, −14.0 LUFS / TP −1.5. Supers: PP Kyoto Light, Kyoto Light Italic (gold accents) and Air Mono labels. The site fonts were fetched with headless Chromium (Cloudflare challenge on HTML) and converted to OTF.
- **Shots:**
  1. Stockroom, Kling 4.0 (24fb6dc4 → edd413a8).
  2. Hands fanning cards, real art composited (b071971b).
  3. Procedural flip (3ce2927f).
  4. Procedural coin scratch.
  5. Tag on a sneaker (5ae7d66f).
  6. Row of tagged sneakers (1a40ff35 → afbe3524, first 2.6 s).
  7. Real Rockrider photo, QR replaced.
  8. Real Kipsta photo, QR replaced, serial removed, Andy's quote.
  9. End card.
- **VO:** Higgsfield seed_audio "Arthur" (e1b86898). **Music:** temp music-box waltz in code (`waltz.py`), kept by Austin. Needs-you 6da0fa23 closed.
- **Known nits (accepted):** the holo reads a little pastel; small inpaint smudge near the coin crumbs in shot 4. The page poster frame carries a burned-in super ("…a QR code and serial number / that belong to one card only."); swap it for a clean frame if Austin wants.
- **Files on the Mac:** `Zendesk Archive/_work/content_mining/films/decathlon/` holds out/ (16:9 web copies), page/ (stills, poster, cover) and tools/ (decedit.py, dec916.py, csrow.py, wm_end.py, cardlib.py…). The 9:16 master (38 MB) is over the 30 MB bridge cap: it's in the chat and on storage as `dec-film-9x16.mp4`.

## Next
1. Thu 5 Nov 15:00 UTC: the reminder posts LinkedIn and checks that IG and FB went live; results go below. If IG failed on the content type, re-post it via Composio once the CDN serves video/mp4.
2. Fri 6 Nov: confirm the YouTube Short stays up (the YouTube lane's test).
3. After the Reel is live: draft the "here's the film" note to Andy (andy.gallego@decathlon.com) and Alexandre (alexandre.voisine@btwin.com) in Austin's voice, with a one-voice check, and hold it for Austin's OK (film-outreach batch).
4. Optional: add the page to `llms.txt`, and add "See it made" cards on /hang-tags and /business-cards/plastic (next Lovable link batch).

## Results
(none yet)
