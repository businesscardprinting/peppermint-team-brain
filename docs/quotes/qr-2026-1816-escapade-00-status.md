# QR-2026-1816 · Karen & Bill O'Brien @ Escapade · frosted plastic business cards · 00-status

Updated 2026-11-05 ~07:55 UTC (Cowork, Austin chat). Thread owner: **Austin** (hold `cowork:escapade-austin`, 24 h). Quote id `1d80f7cd-10e4-4c8a-a8a1-5cb8fa4fe7b7`, link `/quote/QR-2026-1816?t=0b891021-b498-4007-a038-46e184910fb4`.

## Customer
sailonescapade@gmail.com, booking phone [phone removed] (America/New_York). Escapade = luxury crewed sailing catamaran, Caribbean, 9 guests, ~22 charters a year; retired couple, small volume. Came from ChatGPT → /business-cards/plastic. Consult 3 Nov 16:10 UTC with Austin (Wispr `95241dd3`, consultation `adb97cf5`, now `completed` + linked to the quote). Mockup = AI image (storage `consultation-attachments/adb97cf5…/7b719655….png`).
Priorities (theirs): 1 readable info, 2 striking Caribbean water + some beach. Want frosted plastic for uniqueness/water resistance. No QR now, NFC not wanted. Fallback they named: white background.
Promised on the call: visuals + production simulations + pricing by 4 Nov (missed, Austin sick), IG/YouTube links, sample pack once Karen emails her address (not received as of 07:50 UTC).

## Shipped 5 Nov
- Quote QR-2026-1816 created (status quoted, quoted_at 07:48 UTC), 3 options, images on each:
  | Option | 250 | 500 | 1,000 | Landed est. (padded) |
  |---|---|---|---|---|
  | Bright sea, frosted beach (pick) | $795 | $950 | $1,295 | 300 / 360 / 490 |
  | Frosted through | $695 | $850 | $1,150 | 270 / 330 / 450 |
  | Full colour with a printed back | $895 | $1,095 | $1,495 | 330 / 400 / 560 |
  Cost basis LOW–MED, from the QR-1581 frosted build, no vendor quote yet. ~2.6–2.7x.
- 7 customer images in the quote folder (`messages/1d80f7cd…/agent-17938647…`): compare sheet, 3 production-simulation sheets, 3 renders (NB Pro from the simulations; text checked). Two option-C renders rejected (warped layout, duplicated tagline).
- Email in info@ Gmail **Drafts** (draft `r2385775157101995733`), HTML with inline images, signed -Austin. Not sent. Needs-you ask `829acb29`.
- Handoff inbox note to `all` (`93acbe43`).

## Production plans
All: 3.5 x 2 in (keeps their wide layout; CR80 would force a reflow), 30pt / 0.76 mm frosted PVC, R3 corners, UV CMYK, navy logo/type as an opaque screen spot printed last. Type rebuilt as vector, contact lines pulled to ≥3 mm safe, divider ≥0.3 mm.
- **B (pick):** double-hit white under the sea (choked ~0.1 mm), single light white hit under the sand zone (mask follows the surf line, edge hidden in the foam), CMYK, navy. Back blank.
- **A:** no white. CMYK on frost + navy. Washes out held up, muddy on dark surfaces (shown honestly).
- **C:** full double-hit white with a 1.5 mm unprinted frosted border; back = navy flood with logo + website reversed (room for a QR).
Simulation model + scripts (local this session, `/home/claude/esc`): `prep.py` (layer masks from the mockup), `sim.py` (ink T=√R, frost ρ 0.16 / t 0.72, white ρ 0.80 / t 0.07; table / daylight / dark-deck scenes), `sheets.py`. Worth moving to brain repo `tools/plastic-card-flats/`.

## Risks
- Phone mismatch: mockup [phone removed] vs booking 3733. Asked in the email. Confirm before proof.
- Render B shows the sea a bit paler than the simulation; the simulation sheet is the reference.
- Prices are padded estimates. RFQ (frosted PVC, CMYK + selective double-hit white + 1 spot, 3.5x2, 250/500/1,000, air DDP) to the plastic vendors once Austin says go or on her yes.

## Next
1. Austin sends the draft (or edits it). Then Closer owns follow-ups.
2. On her address: comp sample kit with plastic samples.
3. On payment: Orders Autopilot builds plates from the masks (white plate, CMYK, navy spot), proof v1 = layer sheet + simulation, first-piece photo before ship.
