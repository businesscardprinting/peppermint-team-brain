# RiFF RAFF iced-out business cards: unofficial design exploration (round 24, 22 Oct 2026) — LIVE

## Brief (Austin, 22 Oct)
- Hook: piggyback on the "tip toe wing in my jawwdinz" trend. The 2014 song is back in Sep–Oct 2026 through an AI "Rumpelstiltskin dancing" meme.
- Gaudy business cards for RiFF RAFF on Fedrigoni Constellation Jade. Icy blue and white like his music video, grills, silver/holo foil.
- Austin picked:
  - camp roast written so he'd repost it (no fans, politics or class wording in anything public);
  - his stage name on the cards, labelled unofficial;
  - an original trashy trap song (no lifted hook or lyrics, no voice imitation);
  - ElevenLabs credits instead of a Higgsfield top-up.

## Research
- Paper (Fedrigoni spec page): Constellation Jade, pearlescent, embossed one side, FSC Mix, ECF. Textures: E33 Raster, E21 Silk, E36 Riccio (swirl), E48 Intreccio, E52 Metal, E58 Moon. 115/215/350 gsm (E52 300/350).
  - We used **E36 Riccio** (the baroque swirl).
  - Our page: /paper/constellation/e33-raster-emboss.
- Video look (stills from Pitchfork/Stereogum/YouTube thumbnail, in /tmp/rr/ref/mv_sheet.jpg): "winter palace" set.
  - Ice-sculpture throne, white faux fur, frosted bare branches, snow floor, vertical fluorescent tubes.
  - Steel-blue grade: shadows #1a2e48, mids #6585a8, highlights #c2e3f6.
- Meme origin (Know Your Meme, NBC News 7 Oct): an AI clip by Tatyana Tereshchenko (IG Stroinaya), 27 Aug 2026, paired with the song by TikToker @6aimbot9 (29 Sep 2026); X spread from 1 Oct; NFL resurgence 18 Oct. We don't copy the character.
- Song facts (Wikipedia): released 10 Jun 2014, second single from Neon Icon (Mad Decent); video directed by Mickey Finnegan and RiFF RAFF; official video https://www.youtube.com/watch?v=niHSDx4Y_zs.

## Film v1 (16:9, approved 22 Oct: "amazing")
- `riffraff_iced_cards_16x9_v1.mp4`, 43.1 s, −13.7 LUFS, TP −1.2. On the Mac: round-24-riffraff-iced.
- Edit script: `rredit.py`.
- Captions follow the look (blackletter headline + letterspaced caps, white with an icy glow, no panel), per override-2026-10-22-lens-reference-stills-first.md.
- **Five looks:**
  1. The Grill: holo foil teeth.
  2. The Pendant: punched hole, chain-link holo border.
  3. Pavé: edge-to-edge raised glitter.
  4. The Drip: icy-blue foil + raised clear UV drips.
  5. Iced Edges: triplex 1,050 gsm, holo edge foil.
  - Plus a paper caption and the disclosure: "An unofficial design exploration. Not affiliated with or commissioned by RiFF RAFF. Cards and scenes made with AI."
- **ElevenLabs flow** SMe85S17WpcRq1qihKQU ("Peppermint round 24").
  - Paper ref node CxSCpvKZHmloKYTVsDTd.
  - Keyframes (NB Pro, 1K): k1 6XLGIFFcbrZUZwjoLWwU (throne), k2 5lvZpzWu4COeoej67E6y (hero), k3 gIl7CVnrGgRxFs4mHck8 (grill), k4 2WQvumbnMHeFp9nR1nsD (pavé), k5 OzvvvzqVIRuvmlTGQqw1 (pendant), k6 RkJJr2muqlyLj1I0fM6W (drip), k7 1XbAawZ8i2er5ouqh2pX (edges).
  - Kling 3.0 Pro clips: c1 xBvvKr5ZcSGdwjhibBLt, c2 I68Bkgi6xvwep4GxdmOq, c3 uC1Nv23WCNvsA2IEOIao, c4 7Bu2625P35s8YpChgmBT, c5 0CRVH09qv5YZSAJ7gme9, c6 xPFGeDn5Ee0DZp8IKSpz, c7 vrM5jukkaEmKcyAt2RUt.
- **Song:** eleven_music_v2_5, custom lyrics (original), 3 takes. Picked take 1, HXxvHL7ibeXYNTRd474H: hook, verse, break, hook, "Peppermint, very particular" outro, which lands on the end card.
  - **Cut 22.34–29.15 s** (16 beats) in v1: the "three-ply thick" line was heard by speech-to-text as an obscene phrase. v2 (below) keeps the rest of that line and mutes only that phrase. Never reuse "three-ply thick".
- **Spend (ElevenLabs):** 7 images × 2,192 credits; 7 clips × 4,071; 3 songs × 750; ≈ 46k credits ≈ $7.60.

## Copy rules for anything public
Camp, flattering roast of the look; no jabs at fans, class, race-coded words or politics. Always labelled unofficial; quiet AI line.

## 22 Oct, later: approved and shipped
Austin: "the RiFF RAFF version is amazing. Put it on our case studies, optimized. Cut the vertical for all the socials. Hashtag … link out … relate it to that tiptoeing my Jordans meme."

- **Case study is LIVE:** https://www.printpeppermint.com/case-studies/riffraff-iced-out-business-cards-design-exploration
  - Row `41a41fa9`, published 2026-10-22, is_concept, labelled "Unofficial homage · Not a client project".
  - SEO title: "Iced-Out Business Cards for RiFF RAFF: 5 Foil Ideas | Peppermint".
  - Content: 5 decisions, 7 FAQs, 12 keywords, 17 sections, with the film first.
  - Schema rendered on the page: VideoObject, FAQPage, HowTo, Article.
  - Outbound links: Know Your Meme, NBC News (7 Oct), the 2014 video on YouTube (client_url), Wikipedia (the song), the #tiptoeinginmyjordans TikTok tag, and Fedrigoni Constellation Jade.
  - Internal links: /business-cards/foil, /foil, /samples, custom quote, /book, and the Constellation paper page.
  - techniques: foil, foil-holographic, foil-silver, raised-spot-uv, duplex, triplex-layer, edge-gilded, die-cut. No paper id is tagged yet (no Constellation Jade entry was found in PAPERS).
  - **Gotcha learned:** the page 404s until the video src/poster are on our own Supabase storage (`isOwnAssetUrl` in caseStudyValidation), and technique ids must be FINISH_TAGS slugs. Rehost first, then publish.
- **Media:** CS-RIFF-1 (Lovable, storage only) put 12 files in `ai-visualizer/portfolio/case-studies/riffraff-iced-business-cards/`: film_16x9, film_9x16, cover_9x16, film_poster(.jpg/-1600.webp), 7 stills.
- **9:16 v1:** `riffraff_iced_cards_9x16_v1.mp4`, 43.1 s, same timeline and song as the 16:9.
  - Opens on the five-card hero row; image panel 1080×880 over a blurred icy fill; music-video supers on top.
  - Footer "UNOFFICIAL DESIGN EXPLORATION · MADE WITH AI"; 9:16 wordmark end card.
  - Script `rr916.py`. The web copy is 5 Mbps.
  - Not yet on the Mac (it was offline); the copy is in the chat and in outputs.
- **Social, series rr-1, Fri 23 Oct** (the free slot between og-1 at 13:00 and jodo-1 on the 25th):
  - 18:00 UTC: IG Reel (caption tags @jodyhighroller and @we_are_fedrigoni; first comment carries the link), Pinterest video pin (Foil Business Cards board 543106105002609018), YT Short and YT film. All cc_queued for the social poster.
  - 18:00 UTC: TikTok via Buffer post 6ada3e8fad1fc1b552789cba, AI label on; it auto-publishes.
  - 18:30 UTC: Facebook native scheduled video 1450019923718699.
  - Copy: `social-copy.md` (round-24 folder / outputs).
  - Hashtags lead with #tiptoeinginmyjordans, #tiptoewinginmyjawwdinz, #rumpelstiltskin, #riffraff and #jodyhighroller.
- **Handles:**
  - @jodyhighroller is RiFF RAFF's long-standing IG/X handle. It was not re-verified live (Instagram blocks scraping).
  - @we_are_fedrigoni is Fedrigoni Group's IG, per fedrigoni.com.
  - No TikTok handle was tagged.
- **Spend:** about 1 Lovable credit; Firecrawl ~25 credits. No new generations (the vertical reuses the clips).

## 22 Oct ~20:00 UTC: audio fix at 0:22 (v2)
- Austin: "Is the music supposed to cut off mid sentence… at sec 23?" Cause: the v1 cut (22.34→29.15) dropped the whole break line, so the verse ended on "…and the snow" and the hook only came back at 27.5 (5 s with no vocal).
- v2 song (`aud/song_edit2.wav`, take 1): keeps the break line "set it down here, knock knock knock knock". Only "three-ply thick" (23.62–24.58) is replaced by the same 0.96 s of beat from 4 bars later (instrumental). The splice back into the hook is on a bar line (27.45 → 34.26), 20 ms crossfades. Whisper check: no trace of the misheard phrase. Same length, so the picture is untouched (audio remux only, −13.6 LUFS, −1.2 dBFS peak).
- Files: `riffraff_iced_cards_16x9_v2.mp4`, `riffraff_iced_cards_9x16_v2.mp4`, web copies `web/film_*_v2.mp4`. Higgsfield: 16:9 46870673, 9:16 996784da.
- Swapped everywhere:
  - Case-study page: CS-RIFF-2 overwrote `film_16x9.mp4` / `film_9x16.mp4` in storage (SHA verified from Cowork).
  - publish_queue rr-1: all six rows' video_url → the new Higgsfield URLs.
  - TikTok: Buffer post 6ada3e8f… asset swapped.
  - Facebook: new scheduled video 953077297628069 (Fri 18:30 UTC); old 1450019923718699 deleted; queue row updated.

## Next
1. Fri 23 Oct after 18:30 UTC: confirm rr-1 went live (IG, FB, Pinterest, TikTok, YT; YT may hit the daily quota again).
2. Optional: add a Constellation Jade paper id once the paper library has the Jade E36 entry (cross-weave).
3. Watch for a repost or reply from @jodyhighroller and tell Austin if it lands.
