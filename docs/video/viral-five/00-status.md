# Viral Five: status (updated 2026-10-04 09:10 UTC)

## Brief (from Austin)
- Claude acts as the end-to-end viral video studio: director, DOP and writer.
- Make five shareable videos for Peppermint, in any tools or style, and queue them for every channel.
- Credits are approved (Higgsfield +5,000). Choose Seedance vs Kling on quality, not cost.

**Positioning (Austin):**
- North America is the market. Brand DNA: Dallas TX; warehouse in Detroit MI; customers in NYC, the East Coast and California.
- Don't lean on Berlin or on Nour's Berlin/Arabic backstory or accent.
- No founder dependency (Austin wants a clean exit).
- Humor is the lever. He likes mascots and recurring characters.

**Format decision (2026-10-04):**
- The 9:16 master stays.
- Compose every shot centre-safe so it can be cropped.
- Export 4:5 for the FB/IG feed and ads, and 16:9 only for YouTube long-form and the Made Slowly ASMR cut.
- Square is dropped.

## Deliverables
All are 1080×1920 at −14 LUFS.

| # | Video | Status |
|---|---|---|
| 1 | HIGH NOON (25.3 s) | **Posted.** IG https://www.instagram.com/reel/DeDuUxrk4hb/ · FB Page · TikTok. **YouTube: blocked**, see the incident below. |
| 2 | NOTHING PERSONAL (22.6 s) | **Posted 2026-10-04 05:04 UTC.** IG https://www.instagram.com/reel/DeD1xmVCX9_/ · FB video 1769095957719702 · TikTok widget sent. **YouTube: blocked.** |
| bonus | PRESSLEY pilot (18.1 s) | **Posted 2026-10-04 05:04 UTC.** IG https://www.instagram.com/reel/DeD1xZnAbfX/ · FB video 1579634884181215 · TikTok widget sent. **YouTube: blocked.** |
| 3 | THE THUNK **v2** (16.0 s) | Re-cut per Austin's notes; awaiting his go. Script: v5x/thunk2.py. |
| 4 | MADE SLOWLY **v3** (22.3 s) | **Research-first rebuild; awaiting Austin's review.** Details below. Script: v5x/slow3.py (run as `python3 slow3.py 115 0.0`). |
| 5 | NOUR RATES **v3A / v3B** | Austin's v2 notes are applied. He needs to choose A or B, and decide whether the 10/10 card should be Peppermint's own. Script: v5x/nour3.py. |

## YouTube incident (2026-10-04, 08:50 UTC)
**What ran:** the scheduled tasks uploaded HIGH NOON, NOTHING PERSONAL and PRESSLEY through Composio's YOUTUBE_UPLOAD_VIDEO.

**What happened:**
- The API accepted all three (IDs YeeKtGm6dUA, Hk0pfqVKL2k, vb8erDSeDmg). Within about a minute each showed `uploadStatus: failed`.
- I re-staged HIGH NOON with a fresh, verified s3key (22.5 MB) and uploaded it again as TZIMZXtELDU. It failed the same way.
- The channel's uploads playlist now lists all four as "Deleted video".

**What it means:** the problem is on YouTube's side for API uploads to this channel. It isn't the files.

**What we know:**
- `status.containsSyntheticMedia=true` was accepted through proxy_execute (PUT /videos?part=status), so the flag can be set over the API once uploads work.

**Likely causes, to check in Studio:**
- the channel isn't phone-verified;
- an unverified API project's uploads get locked or removed;
- a spam or duplicate-upload strike.

**Next:**
- Austin uploads the three Shorts by hand in YouTube Studio, using the titles and descriptions in `distribution-pack.md` §D and ticking "Altered or synthetic".
- Or he checks Studio → Content / Channel status for a notice. I won't retry by API until that's resolved, because each retry creates another deleted entry.

## MADE SLOWLY v3 (2026-10-04)
**Why it was rebuilt.** Austin rejected v2 as "super AI":
- It used peel-off foil, which is the Etsy/Cricut process, not ours.
- The brush stroke was uneven and looked fake.
- The text on the cards wasn't real.
- The ending was lazy.

**Research.** Four Firecrawl agents gathered real reference photos and the process facts. Twenty references were uploaded to Higgsfield (IDs in m4/ref_ids.json) and used as seeds for the shots.

**Process facts the film respects:**
- The Windmill inks from a drum plus two form rollers. It has no ink disc.
- Foil runs on a heated honeycomb chase, with the die held by toggle clamps.
- Dies are cut in mirror, in brass, copper or magnesium.
- The foil web keeps the punched-out negatives.
- Edge painting: clamp the stack between boards, paint with a black foam wedge brush, fan the cards apart while the ink is tacky. The edges use the same Pantone soy ink batch as the print.
- Foil never goes on top of letterpress ink.

**The council.** Four reviewers: a Pentagram AD, a social native, a 35-year pressman and a wedding letterpress owner. On the first cut (29.7 s), three approved with fixes and the pressman rejected it.

**What changed after the council:**
- New open with text at frame 0.
- Die regenerated without a raised rim.
- Foil web shows the clear carrier film.
- Brush shot regenerated as one continuous stroke (clip 115).
- Drum trimmed past the dripping knife.
- Lower thirds moved up to 68%.
- Ends on the fan in motion.
- Total length now 22.3 s.

**Shot list:**
1. Letterpress card
2. Pantone mixed by weight
3. Ink drum
4. Brass die ("Heat.")
5. Foil web
6. REAL Peppermint foil photo ("HOT FOIL. NOT A STICKER.")
7. Brush stroke ("Same ink. Same batch.")
8. Suite
9. Fan ("Made slowly.")
10. End card with the AI disclaimer

**Still AI:** every shot except the real foil photo. Austin's RED letterpress footage would replace shots 1–5.

**Assets:**
- v5x/m4/st3: die 08n.png, foil web 09_crop.png, brush2.png.
- v5x/m4/vid: clips 102, 103, 112–115.
- v5x/m4/sfx: ElevenLabs foley.

## Pipeline notes
- **Stills:** Nano Banana Pro or GPT Image 2.5.
  - GPT Image 2.5 holds composition and logo silhouettes better as an edit.
  - For an exact mark, render it in PIL first (m4/die_render.py) and pass it as a reference.
  - Stamping dies are mirrored.
- **Video:** Seedance 2.5 omni_reference 1080p.
  - Always pass declined_preset_id 24bae836-2c4a-48e0-89b6-49fcc0b21612.
  - Seedance turns small glossy cards holographic. Use a tight start frame, a card-crop reference, and "NOT holographic".
  - For "brush paints a surface", use a front-on start frame caught mid-stroke.
- **Lip-sync voice:** Seedance re-performs the reference audio, so run ElevenLabs STS on the clip's own audio. On voice-changer nodes, pass voice_id at creation.
- **Instagram via Composio:** write hashtags as plain "#". "%23" posts literally, and captions can't be edited through the API.
- **YouTube via Composio:**
  - uploads currently get auto-deleted (see the incident);
  - proxy_execute endpoints are relative (`/videos`, not `/youtube/v3/videos`);
  - re-staged s3keys: HIGH NOON j8E8eqQIxNhG, 02 GMtmhoDckwyJ, Pressley HnF-I_fqyvCC.
- **Helper:** v5x/hfput.py <media_id> <file> PUTs a Higgsfield upload using the signed URL from the transcript.

## Publishing stack
- **Composio:**
  - Instagram ✔
  - YouTube ⚠ (API uploads get deleted)
  - Facebook ✔ (Page "Print Peppermint", id 1644593742446250, only)
- **TikTok:** Higgsfield connector. Austin submits each widget.
- **Not connected:** X, LinkedIn Page, Pinterest, Threads, Snapchat.

Release plan and captions are in `distribution-pack.md`; the claims check is in `billboards-claims-check.md`.
