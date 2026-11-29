# QR-2026-1270 · Nadia (RMAD, Arar) · honey label concept directions

Owner: Cowork art director (Austin request, 2026-10-03 ~19:40 UTC). Stress test of the AI design / vector engine on Arabic packaging.

## Brand research
- Manahel Odai for Wild Honey (مناحل عدي للعسل البري), beekeeper Fleih Ayadah Al-Hazmi, Northern Borders region (Arar). Snapchat @odi-50, X @50_odi.
- Small producer, award-winning (Paris Honey Awards gold, London, Arab Honey Awards 2023/2024). Not a big-money brand → moderate spend.
- Product: Athel (tamarisk, عسل أثل) honey, 500 g.
- The "weird thing" next to the badge is the **Arar Water Tower** (برج مياه عرعر), 86 m, completed 2021, the city's main landmark ([SPA](https://www.spa.gov.sa/2372817), [Saudipedia](https://saudipedia.com/en/article/4114/government-and-politics/water-and-agriculture/list-of-water-towers-in-saudi-arabia)).

## Vector engine run (the stress test)
| Step | Tool | Result |
|---|---|---|
| Calligraphy key from her JPEG | local (colour key, 10× upscale) | legible but wobbly JPEG edges |
| Clean redraw | Nano Banana Pro 4k image-to-image, job 999fc04b | letterforms preserved exactly **but dropped the sukun** over the tha → added back by hand |
| Vectorise | potracer (local) | `athel_calligraphy.svg`, 11 paths, clean |
| Bee emblem redraw | Nano Banana Pro 4k, job fcaca8cc | clean one-colour mark; bee face reads slightly cartoonish, legs/antennae ~0.25 mm at badge size (below 0.6 mm foil min) → thicken or enlarge in final file |
| Tower line art | Nano Banana Pro 4k ×2, job fffdfd93 kept | faithful twisted silhouette; lattice lines ~0.2 mm → ink only, never foil |
| Ring text, info, awards | typeset (Amiri, Marcellus) via SVG | real Arabic shaping incl. textPath on the badge ring |

Lessons: AI redraw of Arabic is excellent for shape but silently drops diacritics — always diff against the source. Ring text in renders: NB dropped a lam (للعسل → العسل) on 2 of 4 black-label shots; re-prompting with the exact string fixed it.

## Directions (all production-checked against house spec)
- **01 Black Comb:** dyed-through black textured label stock; gold foil on everything (calligraphy + registered emboss, badge, small text ≥7.7 pt); honeycomb in gloss black foil (0.61 mm lines), knocked out 1 mm around the gold. No ink. Spot UV was the first idea but soaks into uncoated stock, hence black foil.
- **02 Tamarisk Ivory:** ivory felt-textured wet-strength label; gold foil + emboss on calligraphy only; everything else one deep-green ink; Arar tower fine line in ink.
- **03 Emerald Arch:** green flood with darker tone-on-tone honeycomb (ink); ivory arch window = bare paper so foil lands on paper (PR2-FOIL-05) with the gold keyline inset 1.5 mm; reversed text ≥8 pt; plus 2" ivory lid seal with gold foil emblem.
- Six award medals → one typeset line (no competition logos).

## Renders kept (Nano Banana Pro 2k, 4:5)
- 01 jar c9a5aff6 · 01 macro adebfdf4 · 02 jar b63c6087 · 03 jar + lid seal db9003cd.
- Rejected: 144364a1 + edeafca8 (ring text lost a lam), c1c388a7 (deckle torn edges, not our product), d6802e68 flat lay + 07cba945 trio (garbled small Arabic), 3e692f4f (no lid), 1d1e2cc1 (added ®, changed diacritics), d76e0da6 (English line turned gold, seal off-spec).
- Spend: 16 Nano Banana Pro images (~40–50 credits).

## Customer send
- Files uploaded to the quote (agent upload tickets) — 4 renders + 3-direction flat sheet.
- Message: `message.html` in this folder. **SENT 2026-10-04 05:07 UTC (08:07 Arar)** via agent_commands c298bbd3 (thread.post) · msg 1a043db0-d53c-4daa-9497-2bcf0e14809f · email 01a1054f-62ed-735d-8be8-c0966c192ca6 · 5 attachments confirmed. Pre-send check: no customer reply, no Austin hold, quote still `quoted`, no order. Internal notes 0e1de248 (staged) + sent note on the quote.
- Price line in the message: 01 and 02 at the quoted $1,095 / 500; 03 + lid seals $265 / 500; final print file built from the chosen concept as part of the order. Consistent with Austin's 21:40 UTC rule: print file built in-house on order; editable source/vector package is separate, premium, not mentioned until she orders.

## Open
- [ ] Vendor VQR-2026-0016: confirm dyed black label stock + second (black) foil for 01, and green flood + arch for 03.
- [ ] Her original vector file still needed (emblem especially).
- [ ] If she picks one: rebuild print file (foil / emboss / ink separations already exist as layers in `gen_flat.py`).
