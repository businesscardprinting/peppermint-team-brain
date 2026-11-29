# Film 2 · Blocks Nutrition · 00-status · SHIPPED, posting (9 Nov 2026 ~19:15 UTC)

Chat: Film 2 (9 Nov 2026), marked complete. Kickoff: `claude/content-roadmap/films/blocks-nutrition-kickoff.md`. Approval held (override 2026-11-03 #1). New rule from this film: `claude/agent-ops/override-2026-11-09-film-lens-from-client-brand.md`.
Mac: `Zendesk Archive/_work/content_mining/films/blocks/` → threads/, tools/ (bn2edit.py v2 16:9, bn916.py 9:16, hero.py, comp.py, wm_end.py), plates/ (v2 real-art composites), out/ (v1 + v2 web copies, v2_mix.wav), page/ (all published media + SHA256SUMS).

## Live
- **Case study:** https://www.printpeppermint.com/case-studies/blocks-nutrition-influencer-pr-box-custom-packing-tape-padded-mailers
  - Row `278f39d1-0643-4e85-9f8f-421aeb6549ec`, product_family `boxes`, cluster `story:influencer-pr-box-packaging`, techniques direct-print / spot-color / two-color / die-cut. 16 sections (intro, film, 6 stills, 4 decisions, booklets, about the film, make your own), 4 decisions, 7 FAQs, 13 keywords, 7 spec items. Builder: `page/csrow.py` (container) → row inserted by SQL, then `validation_passed` set true by hand (the insert leaves it false and the page renders empty until it's true).
  - Live check 19:10 UTC: HTTP 200, title "Influencer PR Box, Custom Tape & Mailers: Blocks Nutrition | Peppermint", JSON-LD Article, HowTo, FAQPage, VideoObject, ImageObject, BreadcrumbList. Firewall/AI-line grep clean (no magnet, vendor, factory, location, price).
  - Links out: blocksnutrition.com, thoagency.com. Internal: /boxes, /packaging, /labels, /samples, custom quote (product=boxes), /book.
- **Media:** CS-BN-1 + CS-BN-1b (Lovable storage only, 2.9 + 1.8 cr) → `ai-visualizer/portfolio/case-studies/blocks-nutrition-influencer-kit/`: `bn-influencer-kit-film-16x9.mp4`, `bn-influencer-kit-film-9x16.mp4`, `bn-film-poster.jpg`, `bn-cover-9x16.jpg`, and 6 stills `bn-*-1600.webp`. SHA verified. The MP4s still serve `application/octet-stream` from the CDN (mimetype fixed in storage; IG accepted that for Decathlon).
- Note: files copied through the outputs folder pick up ~5 KB of metadata, so the published SHAs are the Mac copies' hashes, not the container's.

## Social, series bn-1 (handles @blocksnutrition, @thoagency)
| When (UTC) | Channel | How | Ref | Status |
|---|---|---|---|---|
| Fri 13 Nov 13:00 | Instagram Reel, collaborator @blocksnutrition, mentions + first comment with link, 5 hashtags | social poster | publish_queue 9d2cdcaa | queued |
| Fri 13 Nov 13:00 | Pinterest video pin, board Labels, Hang Tags & Product Packaging | social poster | 30a690e7 | queued (2/day cap is booked by older pins, may slip) |
| Fri 13 Nov 13:30 | Facebook native video (9:16), Print Peppermint page | Composio `peppermint-page`, video 980487181784432 | 42a68b29 | scheduled |
| Fri 13 Nov 15:00 | LinkedIn, Austin's personal profile | one-off reminder `trig_01He9DnassshyJtThWLpAkwY` (one session turn) | c1bdd705 | scheduled |
| Fri 13 Nov 22:00 | TikTok, AI label on | Buffer 6af21ac6b3dd86936aa0b253 | 2ea0bdfc | scheduled |
| Sat 14 Nov 15:00 | YouTube Short | Buffer 6af21ac7eb73f8e77f530a09 | 756f49d7 | scheduled |
| Mon 16 Nov 13:00 | Pinterest image pin (open box, foam insert) | social poster | d3d45903 | queued |
| Thu 19 Nov 13:00 | Pinterest image pin (custom tape) | social poster | c8edbf48 | queued |
| held | YouTube 16:9 film: Buffer rejects non-vertical; waits for the YouTube lane fix | — | — | not queued |

## Story corrections (keep)
- The bottle-insert shipping boxes were never produced; the padded mailer is poly. No "zero plastic", no "recycled".
- **No "magnetic lid".** The 2022 thread (t184767) quoted a magnet box and a shipping box; Nick chose 150 boxes on 23 Nov 2022 and Austin's proof note says "because of the thickness of a shipping box". The film label was changed to "CUSTOM FOAM INSERT" and the page never claims a magnet.
- The final print file (12/16) added the full Blocks logo under the six lines at Nick's request; the film's under-lid art is the earlier version without it (accepted nit).
- Ribbon pull tabs: Nick, 6 Oct 2022, they're there to pull the product out of the insert (paraphrased on the page, not quoted).
- Grey-vs-green border (2016) stays out. **The House Of is credited, not featured.**

## What we made for Blocks (verified)
500 rolls 2 in custom packing tape · 2,500 welcome booklets 4×6 in (t168140, Dec 2021 – 2022) · 1,000 padded 9×12 mailers, two PMS, green to the edge · 150 influencer boxes (ordered Nov 2022, proof approved 3 Dec 2022): brand-pattern wrap, "building a healthier world" on the base front, @blocksnutrition on both sides, "building a healthier world" ×6 under the lid + Blocks logo, black foam insert (~2.8 in) for Core Absorber, Burst, Replenish, Dream, green ribbon pull tabs.

## Brand research (9 Nov, Firecrawl)
- Site look: saturated colour fields (cobalt, lime, hot pink, acid yellow, Blocks green #014E3B, orange #FA3D0D, cream #FCF4EE), white plaster arches/shapes, hard daylight shadows, Bauhaus label geometry. Tagline "building a healthier world".
- Athletes: Kayvon Thibodeaux, Travelle Gaines; AVP's Tri Bourne and Chaim Schalk. 21 NSF Certified for Sport products. No public influencer unboxing found.

## Film record
- v1 (rejected): linen/wood lens, piano score, blank labels, wrong ribbon lift, House Of card mixed in.
- **v2 (approved 9 Nov):** colour-field still life, Bauhaus shape wipes on the beat, real art composited, VO "Juno" + ElevenLabs Music v2.5 via Higgsfield. 39 s, −13.6 LUFS. Labels corrected after approval (box: "150 · CUSTOM FOAM INSERT"; open box: "RIBBON PULL TABS · SIX LINES UNDER THE LID").
- **9:16:** square 1080 crop per shot (no upscaling), each shot's own colour field extended above and below, Kyoto captions from whisper timings, Air Mono labels, native vertical sign-off + end card. `bn916.py`.

## ElevenLabs charge (Austin asked 9 Nov)
- $1,055.34 on 9 Nov = the Business plan monthly renewal ($990 + tax) on Print Peppermint's own ElevenLabs account (info@), upgraded from Creator on 9 Oct from an unidentified login (see `claude/ai-spend/00-status.md`). Nothing in this film ran on that account.
- Austin-only: ask support to refund and downgrade, turn Auto Top Up off, 2FA, sign out other sessions.

## Spend
Higgsfield 170.2 cr (v1 83 + v2 87.2). Lovable 4.7 cr (storage only). Firecrawl ~2 cr. ElevenLabs account 0. LinkedIn: one reminder turn on 13 Nov.

## Next
1. Fri 13 Nov: the LinkedIn reminder posts and marks its row; check IG + Pinterest posted in the 13:07 run, FB published, TikTok 22:00.
2. Note to Nick (nick@thoagency.com) after the Reel is live: here's the film and page, ask for real kit photos and any influencer unboxing posts. One-voice check first; hold for Austin's OK.
3. Optional: add the page to llms.txt and a "See it made" card on /boxes and /packaging (next Lovable link batch).
