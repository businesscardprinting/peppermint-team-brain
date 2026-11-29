# Trade Printer Atlas · 17 Oct 2026

Austin's brief (17 Oct): scour the internet for every printer with an API or MCP we can connect to, wholesale trade pricing, or a reseller discount, even in-a-pinch ones. Focus on North America and the EU, but go worldwide (Morning Print in Korea, India, etc.).

- **Live page (filterable, private):** https://claude.ai/artifact/A9uAUn6bWcZ1FJpwMKZian
- **Full data:** brain repo `docs/vendors/research/trade-printer-atlas-2026-10-17.csv` (+ `.json`), 406 rows × 28 columns.
- **Method:** 8 parallel Sonnet research sweeps (US trade · print APIs/POD · Canada+LatAm · DACH+Benelux · UK+rest of EU · APAC/India/MENA · MCP/agent-ready · specialty). Merged and de-duplicated by domain, then the top claims were spot-checked. Desk research only: nobody was contacted and nothing was signed up for. Every new account is an Austin gate (new vendor).

## Counts
| Measure | Count |
|---|---|
| Vendors | 406 |
| A · connect by API/MCP | 101 |
| Any API | 97 |
| MCP / agent-ready | 43 |
| Trade or reseller pricing | 213 |
| Fit 4–5 | 30 |

By region: Europe 152, North America 129, APAC 58, LatAm 27, MENA/Africa 9, global/unknown 30.

There are also about 180 unverified long-tail names, listed on the page.

## Key findings
1. No premium-card printer with a trade API runs an official MCP that can place orders.
   - 4OVER4.COM's MCP does live price, specs and delivery-by-ZIP, but a human has to check out.
   - Shopify "UCP" agent carts (PrintKeg, StationeryHQ, Arka, printshaQ) also stop at human payment approval.
2. **Best next API routes:**
   - EU: FLYERALARM PRO (best docs, webhooks; we emailed them 3 Oct; needs about €2.5k/mo), Helloprint Connect (up to 25%), Onlineprinters op.connect (up to 25%; letterpress and foil cards).
   - UK/US/EU: Mixam (OpenAPI beta).
   - US stationery: StationeryHQ (white label).
   - Long tail: Cloudprinter (104 countries).
3. **SinaLite API status is conflicting.** Two sweeps saw "not accepting new API applications"; a later check showed a plain form. Confirm by phone or email before relying on it.
4. **Premium trade accounts with no API:**
   - Axiom reseller program, 15–55%. Switch our existing account.
   - Copper Willow: 30% / 40% trade grid; letterpress and foil.
   - Ultradotmedia: trade-only, blind ship.
   - Rise and Shine: letterpress and edge paint, blind ship.
   - Elegante Press: 15% off.
5. **New lanes with APIs:**
   - Packhelp: packaging API, 8% wholesale.
   - Sticker it: sticker API. Sticker Mule has NO API.
   - Printags: NFC/PVC cards from 1 piece, white label, from €19/mo.
   - PromoStandards via PSRESTful: 610 promo/apparel suppliers.
6. **Cimpress consolidation:** Vistaprint, WMD, SAXOPRINT, druck.at, Drukwerkdeal, Pixartprinting, Tradeprint and Exaprint, plus viaprinto and LASERLINE (bought from CEWE in 2026). Treat them as one correlated supplier.
7. **Morning Print = MorningPrint.com** (Creamcsk Inc., Seoul).
   - Gang-run printing; edge foil from about $60 for 200 cards; ships DHL to 200+ countries.
   - Reseller terms on request; no API.
   - 2.1/5 on ResellerRatings, so order samples first.
8. **Asia:** card APIs exist at MHT Design (Japan; needs 30+ jobs/mo) and Wowpress (Korea; domestic only).
9. **India:** no premium-card API printer found (Printrove and Qikink are apparel APIs).

## Proposed next steps (Austin decides; all are new-vendor gates)
1. Axiom: switch to reseller (free).
2. 4OVER4.COM: reseller account, and wire its MCP into the quote agent for live price checks (read-only).
3. Chase the Flyeralarm PRO thread. Ask Helloprint and Onlineprinters about API thresholds.
4. Ask StationeryHQ and Mixam for API docs.
5. SinaLite: confirm whether API signup is open.
6. Order samples from MorningPrint (edge foil) and Copper Willow (letterpress) before any trade account.
