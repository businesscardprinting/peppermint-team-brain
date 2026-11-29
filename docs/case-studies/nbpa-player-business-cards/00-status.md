# Film Q2 · NBPA player business cards · 00-status · v2 SENT to Austin (17 Nov 2026 ~09:10 UTC)

Owner: this film chat (Cowork, 16 Nov 2026; Austin's order: NBPA first, then Buck, Bibl, Tyler Hobbs, Jobot, Macklowe). Queue entry: `claude/content-roadmap/films/queue.md` Q2. Rules: peppermint-video-production + `override-2026-11-09-film-lens-from-client-brand.md` + `override-2026-11-03-content-design-bar-and-approvals.md`.
Approval flow (Austin, 16 Nov): his OK on the 16:9 = go for verticals, social copy and scheduling for auto-post.
**New process (Austin, 17 Nov):** build in stages with his sign-off (1 treatment + sound, 2 keyframes, 3 motion, 4 edit) instead of one-shotting. Skill update proposed to Austin (peppermint-video-production: staged build, VO tail rule, energy-to-subject rule).
Internal only below: prices, contact names, ticket ids never go on a page or post.

## Austin's verdicts
- v1 (17 Nov): "looks a bit generic, the production... the sound also generic"; VO clipped final consonants ("reorder_s"). Wants stadium hype: stomp-stomp-clap, 90s arcade basketball game vibe.
- Stage 1 (17 Nov): **music A (stomp anthem) + Knox voice.** Keyframes: no notes, so the default went ahead (k1 rerolled at true card size, k5 kept as a macro).

## Film v2 (sent 17 Nov ~09:10 UTC)
- 16:9, 36.0 s, −13.1 LUFS, −2.2 dBTP. Whisper on the final mix: "Six years of reorders" intact.
- Cut: LED scoreboard counts 000→450 "PLAYERS" on the stomps → tip-off and catch (k1b) → drop at 8.2 s: slam with white flash + shake (k2) → duplex edge macro (k5, still push + light sweep; the Kling clip e0114bd4 hung) → spin on court (k3, mirrored frames cut out) → locker-room flick of the white back (k4, first 1.3 s only; Kling blanked the text after) → 13 stacks (v1 c5) → courtside handoff (v1 c7) → THINK450 gold edge (k6) → LED clock 2017→2023 "SIX YEARS OF REORDERS" → cards raining on the court (k7) → Peppermint end card.
- Supers: slam-in Air Medium caps + Air Mono gold kickers (site fonts). VO: Knox, cut at silences, arena PA treatment (compression + slap echo).
- Known nits: one flying card in the slam shows a mirrored seal for a few frames; the k3 spin has a jump cut where mirrored frames were removed.
- Jobs: k1b still 1c97f679 → Kling d7688531; k2 305b02e0; k3 a54de9fc; k4 60dd379a; k6 40b3d2b8; k7 31575b90; music A 85241a9e; VO Knox cd1cfc80.
- Files: Mac `Zendesk Archive/_work/content_mining/films/nbpa/` (out/NBPA_film_16x9_v2.mp4 + nbpa_v2_mix.wav; tools/led.py, v2edit.py, v2mix.py). Container `/home/claude/nbpa/v2/`.

## Verified story (Zendesk t76558, t78234, t90576, t97826, t98350, t100023, t102032, t104499, t127094, t131622, t173415, t175094, t187694, t194251, t195696)
- **Sep 2017:** NBPA designer asks for a card for every one of the league's 450 players, 200 cards each; sample pack sent. Spec chosen: 26pt duplex (110# black + white uncoated), clear foil front, black ink + silver on back. Waited on NBPA legal approval.
- **Oct 2017:** first order = ONE sample set (200) with placeholder XXX numbers, "to show to our players". Received: "they look great". After seeing metallic ink vs foil they chose **foil for every set**; we advised clear foil was hard to read → **silver foil** front.
- **Apr 2018:** reorder of **13 player sets × 200** (silver foil front, black ink + silver foil back). One-off player sets follow.
- **Sep–Oct 2018:** staff cards ("after the two employees started showing their new cards around, everyone wanted a new business card", NBPA designer, paraphrase only). **THINK450** (NBPA's licensing/commercial arm) cards from Oct 2018.
- **2020:** spec on record = **32pt duplex, black front / white back, silver foil front, colour print + silver foil back**; orders of 14 and 21 sets of 200; THINK450 at 250/set.
- **2022–2023:** THINK450 on **32pt suede, gold foil both sides, gold edge paint**, 2 x 3 vertical. Last order Aug 2023 (t195696). **Six years, 2017–2023.**
- **Do not claim** cards were made for all 450 players; the 450 is their brief.

## Brand research (Firecrawl, 16 Nov)
- nbpa.com: dark UI #2A2A2E, gold #AB9661, Futura PT; "They are the game." Handles: IG/X @thenbpa, facebook.com/TheNBPA, youtube.com/nbpa.
- think450.com: "The Innovation Engine of the NBPA", IG @think450, X @think450, LinkedIn /company/think450.

## Art (real files)
- 2017 press file (Zendesk t78234 + Drive 0BwdrJJjE3xvyd3RfYlVtSGN5Tnc). Back rebuilt with placeholders: **no real player names on public content.** Higgsfield media: front 821912ee, back d1e29f12, THINK450 08c886ea.
- Site fonts: printpeppermint.com/assets woff2 → OTF (HTML is behind a Cloudflare challenge; assets still download).

## Film v1 (16 Nov, rejected)
- 39.6 s moody boom-bap, VO Marcus. Files on the Mac. Reused in v2: c5, c7, end card.

## Case-study page (drafted, NOT inserted)
- Slug `nbpa-nba-player-business-cards-black-white-duplex-silver-foil`; draft `page/csrow.py`. Swap the stills to the v2 keyframes at ship.

## Consent (open, needs Austin)
NBPA must OK naming/tagging before public posting. Default if silent: page + socials wait for a yes.

## Spend
v1 Higgsfield 197.8 cr. v2 298.5 cr (2990.35 → 2691.8): 8 stills, 3 music, 2 VO, 7 Kling 4.0 clips (one hung).

## Next
1. Austin's notes on v2.
2. On OK: 9:16 cut, page media + row insert (after the consent call), socials.
