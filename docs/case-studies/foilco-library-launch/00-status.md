# Foilco library launch campaign · 00-status

Owner: Cowork (Austin chat, 25 Nov 2026). The library build is tracked in `claude/materials/foilco-library/00-status.md`. Lovable sends are logged in `claude/command-center/lovable-send-log-2026-11-25-foilco.md`.

## Brief (Austin, 25 Nov)
- Announce that the Foilco colour library (222 shades, Foilco names and codes) is now in our foil materials library.
- Message to anyone "married to" a Foilco colour, or with past projects in one: we're happy to keep new work consistent with it.
- Deliverables:
  - social stills (IG, FB, Pinterest, TikTok, LinkedIn);
  - social videos (Reels / TikTok 9:16);
  - a 16:9 announcement video;
  - an announcement **blog article** with SEO/AEO/LLM copy (instead of the usual case-study page).
- Maker to tag: Foilco, IG @foilcoltd.

## Facts checked (for copy)
- Foilco Ltd: Lowton St Mary's, Warrington, UK.
  - Founded 1987 by David Hornby; family-run.
  - Certified B Corp; Zero Foil 2 Landfill scheme.
  - Acquired by Washin (Japan), April 2026. Not used in copy.
- Search demand (DataForSEO, 25 Nov):
  - "foilco": UK 1,000/mo, US 90.
  - "foilco foil" UK 20; "foilco colours" ~10.
  - "foil stamping business cards" US 390 (CPC $9.36); "foil business cards" UK 210; "foil stamping colors" US 30.
  - Target: the brand + code long tail. Volume is small, intent is high.

## Rules applied
- No "made with AI" line anywhere (override 2026-10-24). The blog says the chips are "renders built from the real Foilco swatches".
- Firewall: Foilco is public; never name or imply the press partner, location, costs or freight.
- Logo: the exact header wordmark (`public/brand/peppermint-wordmark-dark.svg`), rendered cream on ink.
- Fonts: PP Kyoto / PP Air woff2 can't be pulled (binary via Lovable read_file is garbled; repo access denied). Stills v1 use the free site stack (Fraunces Light / Instrument Sans / DM Mono). The script re-renders in seconds if Austin drops the PP files in `FOILCO Samples/_fonts/`.

## Shipped (25 Nov)
- **Stills v1** (9 files, no generation spend: PIL composites of the library chips plus the real wordmark).
  - IG carousel ig-01…ig-06 (4:5): hook, name+code, bright, holo/effect, pigment/pearl, continuity.
  - pin-01 (2:3), wide-01 (1200×628, LinkedIn/FB), story-01 (9:16 cover/story).
  - Mac: `FOILCO Samples/_campaign/stills-v1/`. Script: `_campaign/stills.py` (also in /home/claude/camp).
  - SHA-256 (for the storage check): ig-01 0cdc1cf4…, ig-02 95298633…, ig-03 ddda320d…, ig-04 81bf3743…, ig-05 b1a057e0…, ig-06 6b09ca68…, pin-01 5d10ba64…, story-01 d2925c60…, wide-01 03e48a59….
- **Blog draft** in `content_articles` (id 90a8cf87…, slug `foilco-foil-colours-now-in-our-foil-library`, URL /guides/foil/…, 1,241 words).
  - Article + FAQPage JSON-LD (6 Q&As), Foilco as about/mentions (sameAs foilco.com + IG).
  - Target keyword "foilco foil colours" plus 8 secondaries. Status **draft**.
  - Copy also at Mac `_campaign/foilco-blog-article.html`.
- **Social copy** for IG carousel, Reel/TikTok, FB, LinkedIn, Pinterest, YouTube: `social-copy.md` (this folder + Mac).
- **Film treatment** (stage 1, text): `film-treatment.md`.
  - Idea "a foil code is a promise"; 8 shots, mostly hyperreal stills with motion done in post (Austin's preference).
  - VO script; 3 music directions; spend plan ~30 Higgsfield credits plus ElevenLabs.
- FOILCO-CAMPAIGN-1: storage-only upload of the 9 stills to `ai-visualizer/campaigns/foilco-library/` (queued in Lovable).

## Decisions waiting on Austin
1. **Library copy line.** The seed says "an AI concept render guided by real photos" vs the no-AI-lines override. Default: drop "AI" when the seed is applied ("a concept render built from the real Foilco swatch").
2. **Film picks:** music A/B/C, VO (Lorcan) or supers only. Default: music A; supers only for social, Lorcan VO for the 16:9 master.
3. **Tomorrow's DB step.** Cowork tried to schedule a 06:05 UTC one-shot to apply the parked seed + activation. The auto-mode check blocked creating the scheduled task. Austin either OKs the scheduled task (one run, ~$1–2 of Claude usage) or says "apply the Foilco seed" in any chat after 06:00 UTC.
4. **Launch timing:** hold the blog (draft) and all socials until /foil/foilco is live. Publishes are currently not reaching the live site (25 Nov send log, PUBLISH-BUILD-1).

## Next
1. 26 Nov 06:00+ UTC: apply the seed + activation via Lovable, verify 222 active, set the blog hero_image_url / og_image_url from storage.
2. Austin publishes (once publishes work) → check that /foil/foilco returns 200 → set the article to published → queue socials (IG via publish_queue/social poster, TikTok via Buffer, FB native, LinkedIn, Pinterest) in free slots.
3. Film stages 2–4 in a **fresh chat** (one chat per video): music + VO takes → keyframes → motion → edit → 16:9 + 9:16. Embed in the blog (`youtube_embed_url`) after approval.
