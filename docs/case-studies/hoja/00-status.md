# Round 17: HOJA DE VIDA, "A leaf of life." (14 Oct 2026)

Austin's brief (14 Oct): make HOJA our next case-study film and landing page. Their site for the brand. Check the specs (PMS?). The holographic foil is the star. They're from Texas, like us. A husband-and-wife startup: "let's do them a solid." Pick the DOP/director lens.

## Facts (records)
- Order PP-2026-0622, 250 cards, 3.5 × 2 in. 32 pt duplexed uncoated white cotton, PANTONE 375 C flood both sides. Front: holographic foil veins + registered deboss, black foil logo + deboss. Back: holographic foil veins + registered emboss, contact details in black ink.
- Brand (drinkhoja.com): sparkling botanical energy drink, Austin TX; "ride the wind"; name = résumé / "leaf of life"; founder Curtis Bomgaars with his wife.
- Firewall kept: no price, no reprint, no production details. The internal proofing-agent QC test (Drive) was not used.

## Look
The Tree of Life (2011), DP Emmanuel Lubezki, shot in central Texas: magic-hour backlight, wide lens close, wind. Named only in page copy, never in prompts. No real likenesses (the couple are anonymous silhouettes from behind).

## Built
- Refs (Higgsfield): front art 7c47f831, back art with contact lines erased ee02af60, real-card frame f458d58d, Curtis's leaf photo 0deec658.
- Keyframes (nano_banana_pro): k1 oak 3dfe26b2, k2 leaf 0c16acec, k3 card in sun dbc0287a, k4 foil macro 5e8b2530 (first attempt 37554dc0 failed), k5 back emboss 22eda9ec, k6 fence post ce45d33f, k7 couple 5afd3b7b.
- Kling 3.0 pro: c1 4ff3ec0f, c2 2dd7c344, c3 da32d1e0, c4 c5001cad, c5 8d58b1f9, c6 57f71ae9, c7 2784ab02.
- Music: sonilo_music m1 3637302e (nylon guitar + charango, used), m2 1ba47b39 (alt). Whisper: no vocals.
- Real footage: WhatsApp clip, front only (0–1.85 s), inset. The back (with contact details) is not used anywhere.
- Film: hojaedit.py → hoja_16x9.mp4, 53.0 s, −14.0 LUFS, peak −3.3. Web copy 23 MB.

## Shipped
- DB row `hoja-de-vida-holographic-leaf-business-cards` inserted as a DRAFT (published_at null, not featured). Cluster story:hoja-holographic-leaf; cotton_32pt; holo + black foil; deboss/emboss/duplex; PANTONE 375 C unmapped ink. 16 sections, 4 decisions, 6 FAQs; md5 of sections/decisions/faq verified.
- CS-HOJA-1 rehost (11 files) sent ~09:14 UTC; it waited in Lovable's queue. 13:01 UTC check: all 11 files live with the right types (film 23,046,602 bytes, matches the local copy). Not resent.

- 14 Oct ~17:30 UTC (Austin: "post it ... render the social version, and schedule it"): page PUBLISHED (published_at set, not featured). Live: /case-studies/hoja-de-vida-holographic-leaf-business-cards.
- 9:16: hoja916.py → hoja_9x16.mp4, 36.2 s, −14.0 LUFS (hook "Their business card is a leaf.", real front footage native vertical, spec card, end card). Higgsfield: video a253fc1e…mp4, cover 23da4ec7…jpg; pin images 59579d50 (foil macro), da756233 (front/back).
- Social Wed 21 Oct 15:30 UTC (publish_queue series "hoja-1"): FB scheduled natively (video post 1131454542864351); IG Reel, Pinterest video pin (Foil Business Cards 543106105002609018), YouTube Short + 16:9, TikTok draft via scheduled task trig_01WFRf8vbzGqxjWoYuFWVnuH (run once 21 Oct 15:28 UTC, auto-approve, model Opus by default). Image pins cc_queued 22 and 23 Oct 13:14 UTC. Copy: inline in the task prompt (project was out of room for social-copy.md); file copy on the Mac round-17-hoja/social-copy.md.
- 21 Oct 15:30–15:33 UTC, live: FB https://www.facebook.com/reel/1131454542864351/ · IG https://www.instagram.com/reel/Dewu_IYjaiG/ (media 18465599035141258) · Pinterest video pin https://www.pinterest.com/pin/543106036340790566/ (AI_MODIFIED). YouTube Short + 16:9 NOT posted: daily upload quota hit (429); queue rows left cc_scheduled_external with last_error. TikTok draft form waiting for Austin (session f795e0c2…, expires 17:29 UTC). publish_queue updated.

## Next
1. YouTube: re-upload the Short and the 16:9 once quota resets (copy is in the trigger prompt; rows 165fe89e / 6cab1c34).
2. TikTok: Austin submits the draft form (or re-prepare if it expired).
3. Internal links from /business-cards/foil and the holographic pages (next Lovable link batch).
4. Optional: tell Curtis the page is up (Austin's call; one voice).
