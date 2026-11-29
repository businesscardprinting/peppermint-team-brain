# PP-2026-0766 · Andy Biller @ WaveCore · cold-foil business cards (status)

**Order:** 500 × 3.5×2 in, 16pt, 4/4 CMYK + silver cold foil both sides + spot UV over the front foil. $195. From QR-2026-0129. No hard date.
**Owner:** Orders Autopilot.

## Shipped
- 2026-10-05 18:19 UTC: intake message (cmd ab2bff44).
- 2026-10-06 13:27 UTC: proof v1 (fronts A/B, Aurora's v02 foil clean-up; cmd 5c557a22, review ebc493b1).
- 2026-10-07 01:26 UTC: Andy sent his own revised art (WaveCore-Card-Front.svg rev 2, WaveCore-Card-Back.svg rev 4) via the collaborator uploader; 02:22 he confirmed they replace A/B. Aurora re-attached both at 07:36 (msg a15ab6f8).
- **2026-10-07 ~08:07 UTC: proof v2 + plates v03 SENT** (run 98; cmd 3ad8bdab, review 203ae200, msg eacef6fb). Lane 1, built straight from his files.
  - Foil = every white face of his art (vector, his geometry); spot UV = front foil silhouette (XOR 0).
  - CMYK 600 ppi FOGRA39, rich black C60 M40 Y40 K100, CMY choked 0.17 mm off the foil in the flood only; his cyan/blue/violet tints print over the foil.
  - Separate Pressman: PASS WITH NOTES. PAY-ATTENTION (guideline): front axis line 0.12 mm, entry stroke 0.175 mm, strand tips ~0.17 mm (his drawing).
  - Plates v03 (in review 203ae200): FRONT_1-CMYK, FRONT_2-COLD-FOIL-SILVER, FRONT_3-SPOT-UV, BACK_1-CMYK, BACK_2-COLD-FOIL-SILVER (+ SVG masks).
  - Asked Andy one thing: his new back drops the website line (v1 had WWW.WAVECORE.TECH), on purpose?

## Pending
- Andy's answer + approval. On approval: vendor in the same run with plates v03 (cold foil + spot UV on 16pt → same route as v1 planned).
- 12 h nudge ~20:07 UTC Oct 7.

## Build notes
- `build.py` (this folder) = run-98 build (proof v2 / plates v03). Inputs: Andy's two SVGs (on the order, msg a15ab6f8). Front viewBox 2100×1200, back 1660×948, both = trim; bleed added by extending the viewBox 1/16 in and the black rect. Foil mask = front `#front-outline` + the two stroked paths under the artwork transform; back = `#symbol` + `#wordmark` (logo transform) + name/title/phone/email paths. Fonts: Montserrat (fontsource woff), logo `claude/brand/peppermint-logo-dark.svg`.
- Run-81 v1 build (Aurora's A/B masters) is superseded.
