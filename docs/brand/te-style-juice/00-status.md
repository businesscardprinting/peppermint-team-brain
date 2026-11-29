# TE style juice: status

**Updated:** Fri 9 Oct 2026. **Stage:** plate kit written, pilot renders out for Austin's review. Nothing on the live site, nothing sent to Lovable.
**Pages:** plan https://claude.ai/artifact/CUv6xzLfBGGPkodXeNC3dk · pilot review https://claude.ai/artifact/5aq8q5LDz5u4ZGhLFYFtNB (his Ship/Redo/Drop picks land in its db collection `verdicts`; read with ArtifactData list).
**Verdicts:** `claude/agent-ops/override-2026-10-09-te-style-juice.md`.

> **Gate:** nothing from this initiative goes live until Austin has made his picks on the pilot page. The 8 Oct "hold everything" was lifted on 9 Oct for the plate kit and test renders only.

## Austin's 9 Oct decisions
- Light mode: grey chrome + coral signal, approved. Needs a matching dark mode (proposed on the pilot page, awaiting his look).
- Build codes (CL-16, ST-20, RF-20, PE-32, HF-32, LP-48, SS-03): approved. Not implemented yet.
- Plate kit: approved and written (`photo-plates.md`).
- Pilot: render the 12 key images in Higgsfield, he reviews personally. No formal A/B; before/after read after shipping.

## Pilot 01 (9 Oct): 12 images + 1 dark twin
Higgsfield nano_banana_pro 2k, templates from `photo-plates.md`, the real site photo as the only reference.
| id | where | plate | job | my note |
|---|---|---|---|---|
| t01 | Foil tile (Maison Cas Rares) | catalogue | 8a39ee00 | ready |
| t02 | Letterpress tile (TUSK) | catalogue | b8f6b23d | ready |
| t03 | Thick tile (Oppenheim) | catalogue | e0ec3fc6 (v2) | ready; v1 6c3dff60 mixed the back's contact text into the front |
| t04 | Black tile (Challenger Brokers) | catalogue | 9eb48d0d | ready |
| t05 | Metal tile (engraved monogram) | catalogue | 6cb63a0d (v2) | ready; v1 23fddd60 kept the "laser ipsum" placeholder from today's image |
| t06 | NFC tile (Minor Figures) | catalogue | 7a574362 | ready |
| h01 | /business-cards hero (material range) | family | 085c2aa5 + real pinwheel composite | ready |
| h02 | /wedding-invitations hero | family (flat lay) | ad56034e | small type on details/RSVP garbled: composite real type before publish |
| h03 | /packaging hero (Halden kit) | family (row) | 452dd7d1 | ready |
| h04 | /boxes hero (Ashgrove) | catalogue | 5edbe183 | ready; lid rests at an angle |
| h05 | /samples hero (sample fan in hand) | scale | f28cfd01 (v2) | v1 e0fe8788 gold looked like gold leaf; check pinwheels vs vector before publish |
| h06 | /stationery hero (Fennwick & Roe letterhead) | scale | 5de9cf48 | letter body garbled up close: composite real type before publish |
| d01 | Foil tile dark twin (graphite #2B2926) | catalogue | c2a43a4e | shows the dark-mode swap |
Spend: 16 renders at roughly 2 credits each.

## Dark mode proposal (contrast-checked)
Light: page #F3F1EC, surface #E4E0D9, raised #FBFAF7, text #141414 (16.3:1), secondary #5F5B55 (6.0), hairline #D3CEC5, bands #0B0B0C, coral fill #FF4F5E with ink text (5.7), coral text #BE2435 (5.3).
Dark: page #121110, surface #1C1B19, raised #262422, text #EDEAE4 (15.7), secondary #A39E96 (7.1), hairline #34312D, bands #070707, coral fill #FF4F5E with ink text (5.7), coral text #FF6B78 (6.9). Catalogue tiles get a graphite dark twin served by theme.

## Next steps
1. Austin picks on the pilot page.
2. Then: fix the flagged images (composite real type on h02/h06, check pinwheels on h05), render dark twins for the shipped tiles, and write one Lovable job that swaps the picked images (with captions per the plate kit). Check the ACTIVE-BOARD queue first; the bc-revamp lane (`claude/bc-revamp/`) owns these pages' layout.
3. Palette + dark mode tokens: one Lovable job after Austin OKs the dark pair (coordinate with BC-1 plinth tokens and the TYPE-1 spacing sweep).
4. Build-code registry: parked until Austin says go.
