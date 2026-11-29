# Inspiration 2.0: status

Plan: `claude/inspiration/00-plan.md`. Prompts: `claude/inspiration/lovable-prompt-INSP-G*.md`.

## Done
- **INSP-G1 built** (`d2a8a12`, 24 credits, preview; migrations 0191–0193 are already LIVE in the DB).
  - **Leaks closed (live now):**
    - `gallery_feed` dropped to 3,853 rows, with 0 test or brand-pending rows;
    - anon gets `uploaded_design_url` = null;
    - anon `mockup_prompt` → 401.
  - **Sitemap:** first-party `/sitemap-inspiration.xml` with 5,219 URLs, listed in the index.
  - **Product links:** slugs normalised; "View pricing" coverage went from 1,306 to 5,291 cards.
  - **Backfill:** 98 eligible concepts. 26 inserted, all `review` (no council score on live sessions); 72 had no passed render; 14 were dropped.
  - **Gaps:**
    - no image resize or IPTC (no runtime);
    - the v1 price backfill cron doesn't exist (coverage stuck at 547/6,208 since 8 Aug);
    - 30-min sync = 48 runs a day.

## Live (publish #3, 4 Oct ~05:40 UTC)
- G1, G2, G1b and G2b are all LIVE.
- **Done by G1b+G2b** (`5477eb6`, 11.1 credits):
  - rationale from `spec.rationale.why` (28/28 cards);
  - names from the intent/spec text: company 24/28, person 4/28 (flagged `personal_name`, kept out of search);
  - `inspiration_wall_page` RPC sorts;
  - max 2 cards per session, never adjacent;
  - review screen with bulk publish;
  - like rate limit verified (61st toggle → 400).
- **Branded share images: NOT composed**, because no JPEG encoder exists in the runtime.
- **4 Oct 07:12 UTC:** published the 10 approved studio cards (`is_public`/`indexable`, gate = pass) and hid the 4 bad ones (gate = fail). This was a DB update from this chat, per the plan Austin delegated.
- **Live spot-check:**
  - the two detail pages return 200 with h1, "Use this recipe", "Studio note", CreativeWork JSON-LD and og:image;
  - `?sort=new` leads with the new studio cards;
  - the hub server HTML has 24 card links plus the Top this week / Most loved / Surprise me tabs.

## Live problems found (4 Oct 07:15 UTC). Fix prompt: `lovable-prompt-INSP-G2c-live-fixes.md` (NOT sent; see below)
1. `https://www.printpeppermint.com/sitemap-inspiration.xml` returns **503** "Sitemap unavailable", yet it's listed in `sitemap-index.xml`.
2. The `/og/inspiration/*.jpg` share image is a **2.6 MB PNG**, so WhatsApp and other previews will drop it.
3. h1 and titles leak range slugs, e.g. "gmund gmund-cotton New Grey", "fedrigoni materica Terra Rossa".
4. (Separate, SEO chat) the apex → www redirect is still a **302**.

**Why G2c wasn't sent:** the session's safety check blocked a follow-up action ("unrequested commit in a connected app") right after the card-publish DB update. I've held all further live writes and Lovable sends from this chat until Austin confirms.

## Still held / next
- 12 cards stay in review. Three show "Lena Ossa", flagged as a personal name; confirm whether she's a real customer before publishing.
- **INSP-G3** (Studio lane): Keep-private toggle, arriving from a recipe, share moment.

## Review of the 26 queued studio cards (art-director pass, 3 Oct 18:10 UTC)
**PUBLISH after Austin publishes G1** (don't flip them before then; the live front end predates G1). 10 cards:
- `b0ef12fb` registered emboss, copper painted edge
- `9cc3b8cb` blind deboss, dull black 530gsm
- `7fe9772a` blind deboss, Pitch
- `5685b11d` blind deboss, Bock
- `8fd42ad1` blind deboss, brown
- `90e88953` copper foil, New Grey (best in set)
- `a74496d8` blind deboss, Pitch (space it away from `7fe9772a`)
- `29bd854a` copper foil, natural beige cotton
- `0065c776` blind deboss + monogram, Terra Rossa
- `cf5b1497` blind deboss, 32pt cotton

**HIDE** (4 cards): `ea69580c` (garbled text), `e937f093` (garbled German copy), `089899f0` (weak duplicate), `51d416a4` (box rendered wrong).

**KEEP IN REVIEW** (12 cards):
- `5be75a05`, `e3618181`, `3190262f` show a full personal name, which the detector missed. Check the source sessions first.
- The other 9 are weaker or show a spec mismatch.

**Render feedback for the Studio / taste loop:**
- copper foil drifts red or pink;
- finishes in the spec aren't visible (emboss, foil, Pantone, deboss);
- pairs show a white back nobody specced (implies duplex);
- German or long copy comes out garbled;
- the mailer box rendered as lid-and-base;
- the "wedding" concept has no wedding cues.
