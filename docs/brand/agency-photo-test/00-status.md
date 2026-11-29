# Agency photo style test (21 Oct 2026), status

**Ask (Austin):** explore a Lundgren+Lindqvist-style "Euro agency" photo look for the site and Studio outputs: clean, neutral, bold, minimal; the work is the star, not the styling. Chat and test only, NO Lovable work yet.
**References:** L+L portfolio screenshots (3 long pages) + Uniscent case study (film-graded, matte, grainy; 6 s logo loop: vector construction > solid > outline > deboss on grey > deboss on tan > over flower photo).

## Test 01 (Higgsfield, 7 images, ~14 credits; Higgsfield served nano_banana_2 for nano_banana_pro requests)
| # | Job | Seed | Idea | Verdict (Claude) |
|---|---|---|---|---|
| 1 | 9d328424 | Ghyabi 9ac8ea63 | hands, pale wall, window band | strongest. Small text garbled ("Suits 0", "CED"), red edge faint |
| 2 | 835ac010 | Jemm eb19a9ae | 3 cards on perforated steel | concept good, reads CGI/moody; needs daylight + smaller cards |
| 3 | 3c7020d4 | Palmer 2e655e22 | card + walnut shavings | Pinterest-cinematic (golden light, shallow DOF), off-style |
| 4 | f800ff12 | Kenosis 34f74bea | museum flat-lay | reads as PSD mockup; flat light kills it |
| 5 | b216c05a | Davis Glass 75d0bd41 | half behind reeded glass | strong, witty, neutral |
| 6 | b5cff55c | edge stacks 692472ca | 6 edge colours, low sun on birch | strong, closest to L+L |
| 7 | 77051631 | none (Studio concept) | deboss card, linen, olive pits | lovely but Kinfolk-soft, not bold |

**Film grade:** `filmgrade.py` (deterministic: lifted blacks, rolled highlights, -30% sat x strength, split tone, mid-weighted grain), strength 1.6 shown. Finding: the grade shifts product colour (edge reds go brick, orange goes rust), so it can't sit on colour-accurate product images.

## Early rules (draft, not approved)
- One idea per frame (a prop or place that belongs to the client's story), witty not decorative.
- Neutral true colour, one soft directional source, deep quiet shadows, everything sharp (f/8), lots of air.
- Avoid the words "window light / workshop / cosy" alone: they push the model to golden cinematic. Say "neutral daylight, overcast, 5500K".
- Flat top-down needs a real directional light or it looks like a mockup.
- Film grade = mood/world images only; never on swatches, edge colours, foil or paper tiles.

## Pending (Austin)
1. React to test 01: which frames feel right; neutral vs film.
2. Where it would live: site case studies / worlds vs product tiles (current standing override: case-study heroes = dark plinth plate 9).
3. Next test once he picks: round 2 on his favourites + Studio prompt block.
