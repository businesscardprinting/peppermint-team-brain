# Jemm case study — status (21 Oct 2026, LIVE with the Ex Machina cut)

## Shipped 21 Oct
- **Page live:** https://www.printpeppermint.com/case-studies/jemm-neon-green-nfc-business-cards-on-black-pvc
  - case_studies row dddb3955, published 2026-10-21, not featured.
  - Schema on the live page: FAQPage (6 questions), VideoObject, HowTo (4 steps), Article. The firewall check found no vendor, country or cost.
  - Old draft row f8cdf3f9 (`jemm-bright-green-nfc-paper-business-cards`, the wrong paper story) stays unpublished. Agents don't delete; Austin can archive it.
- **Media:** `ai-visualizer/portfolio/case-studies/jemm-neon-green-nfc-pvc/`, 11 files, SHA-verified. Sent in CS-JEMM-2 and 2b.
- **Films:**
  - 16:9 v2, 42.1 s. Same as the v1 Austin approved, except the tap super now reads "One tap opens their link. Rewritable any time."
  - 9:16 v1, 33.6 s. Hook-first, dark panel supers, Austin's real chip photo full-bleed, wordmark end card.
  - Both are on the Mac in round-22-jemm.
- **Fact fix applied:** NFC is ONE URL (https://jemm.ai) on all 38 cards, NTAG215, unlocked. It is not one link per person (inbox 2026-10-21-jemm-nfc-encoding-barry). Removed "each card opens its owner's own page" from the film and spec items.
- **Copy softened:** removed two unverified claims, "brand files' Pantone didn't match" and "held against their brightest card".

## Social series jemm-1 (publish_queue)
| When (UTC) | Channel | What | How |
|---|---|---|---|
| Mon 26 Oct 13:00 | Instagram Reel (9:16) | No tag: no official Jemm IG handle found | social poster trigger |
| Mon 26 Oct 13:00 | Pinterest video pin (9:16) | NFC board 543106105003295395 | social poster |
| Mon 26 Oct 13:00 | YouTube Short (9:16) + YouTube film (16:9) | | social poster |
| Mon 26 Oct 13:00 | TikTok (9:16) | Buffer post 6ad875f993871d948efda349, AI label on | auto-publishes |
| Mon 26 Oct 13:30 | Facebook native video (9:16) | Video 2172177093677289, account alias `peppermint-page` | scheduled on the Page |
| Wed 28 Oct 13:10 | Pinterest image: hero cards | Plastic board 543106105002583066 | social poster |
| Fri 30 Oct 13:10 | Pinterest image: real proof photo | NFC board, ai_modified=false | social poster |
| Mon 2 Nov 13:10 | Pinterest image: UV vs spot | Plastic board | social poster |

The slot was picked to avoid the other hero series: hoja 21 Oct, ldr + fandom 22, og 23, jodo 25, what-if-4 27.

## Round 22b: Ex Machina lens re-render (21 Oct, APPROVED and LIVE)
- Austin asked for a director/DOP lens plus a score that fits it. Pick: Ex Machina, DP Rob Hardy. This is ON-THEME (AI client) and noted as a deliberate exception to the new contrast rule (`claude/agent-ops/override-2026-10-21-case-study-director-lens.md`, `claude/video/director-treatments/lens-rotation.md`).
- Look, in craft words (no names in prompts): glass-and-concrete house in a misty northern pine forest, cool overcast daylight plus one warm practical, symmetrical and still, vintage anamorphic character, lifted blacks, mint as the only saturated colour.
- Higgsfield refs re-uploaded (old full IDs lost):
  - old keyframes 806a3c08 (k1), c37218e9 (k2), 8d422918 (k4), dea5f781 (k6);
  - swatch photos 3fa5f1b5, 7631134c, ef3623cd;
  - press refs 6e652ac9, a730e497; squeegee cfcd4270.
- Keyframes:
  - k1b b96b0f2c (logo fixed; the first try, a48de745, drew a faceted diamond)
  - k2 cb4dfbb9
  - k3 c7407726
  - k4 85b28097
  - k5 7ce2373e
  - k6 b7742147
- Kling clips:
  - c1 1a122f32
  - c2 001ab88b
  - c3 90c426ae
  - c4 79f2b29a (punched in to 72%)
  - c5 cfe3cdc1
  - c6 2b91a501
- Score: ElevenLabs flow fTS6uxuEUk8iE45W9qGy, 4 takes (~$0.59). No vocals in any take. Picked 2oCaSmNLxj8ahmoGSi3L: modular arpeggio, filtered-noise riser peaking at 24.0 s, bass section 24–36 s, resolve and fade. The cut lands the squeegee macro on the 24.0 s hit.
- Film: /tmp/jm3/jedit3.py → jemm_exm_16x9_v1.mp4, 42.5 s, −13.0 LUFS, −1.9 dBFS peak. Sent to Austin, backed up to the Mac in round-22-jemm.
- Spend so far: about 7 Nano Banana + 6 Kling ≈ 60 Higgsfield credits (276.8 at start), plus 4 music takes.
- **On approval:**
  - cut the 9:16 from the new clips (j916 style);
  - re-export the stills (hero, uv-vs-spot, press, squeegee, swatch-match, nfc-tap) plus the poster and cover;
  - overwrite the same storage paths (storage-only Lovable message, upsert);
  - leave the page row as is (same URLs; bump uploadDate);
  - Buffer TikTok and the publish_queue rows pick up the new file at the same URL;
  - Facebook video 2172177093677289 has the OLD file baked in. Schedule a new FB video and ask Austin to delete the old one (agents don't delete).

- **Austin approved (21 Oct): "that's much better"; replace the page video and recut the vertical.**
- 9:16: /tmp/jm3/j916_3.py → jemm_exm_9x16_v1.mp4, 34.25 s. Music offset 7.2 s so the riser hit lands on the squeegee macro. Backed up to the Mac in round-22-jemm.
- New media under NEW names (`*_v2*`) so nothing gets served from cache; the old files are kept. CS-JEMM-3 (`umsg_01m5faccq5ezrvqjc2jpv9wtn1`): 10 files, SHA-verified by us.
- Page row dddb3955 updated: hero plus all 6 AI stills plus the film and poster now point to the v2 files; the proof photo is unchanged; 2 alt texts refreshed; duration PT43S. Live HTML checked: v2 files served, firewall clean.
- publish_queue jemm-1: all 9 rows repointed to the v2 video, cover and images.
- Buffer TikTok 6ad875f993871d948efda349 edited to film_9x16_v2.mp4 (34.25 s confirmed).
- Facebook: NEW scheduled video **2317889955611180** (v2), same slot, 26 Oct 13:30 UTC. The **OLD scheduled video 2172177093677289 (v1) is still on the Page queue.** Austin must delete it in Meta Business Suite before 26 Oct 13:30 UTC, or both post. Agents don't delete posts.

## Open
1. Fluorescent or standard 3385 C mix: Austin's word is "neon fluorescent". The page says "neon spot ink"; "fluorescent" appears only as a keyword. Switch the copy if he confirms.
2. LinkedIn is the best-fit channel for a B2B AI client but is not connected to any posting tool. Austin to decide.
3. On 26 Oct, confirm all 6 video posts went live (and that only ONE Facebook video posted), then mark them cc_posted.

## Build history (round 22)
- Refs (Higgsfield): press 0a3bfe33 / 1374af87, squeegee 493f4e0c, Austin's swatch photos eb19a9ae / 8edd5d51, logo 51349c86.
- Keyframes k1 34dbf96f, k2 03f71e46, k3b f4b31d28, k4 4cec9e7d, k5 2d72155c, k6 7108d325.
- Clips c1 73a9279b, c2 3db41991, c3 3fc09f71, c4 ce00d3a0, c5 29e8b524, c6 8a470ede.
- Music: ElevenLabs gen iQG6ALavIkdKvK7U43nR.
- Scripts (project folder): jedit.py (16:9), j916.py (9:16), cs_row_v2.py (page row).
