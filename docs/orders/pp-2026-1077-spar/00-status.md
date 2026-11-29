# PP-2026-1077 · Spar @ Spar Street (Maui sculptor) · artist cards + holdovers · status

Owner: Cowork (Austin chat). Customer channel: Austin texting him on GV [phone removed], prefers text). Order-thread emails still fail (emailed:false), so anything posted on the order must also go by text. Orders Autopilot owns the approval → production handoff.

## Order
- QR-2026-1563 → PP-2026-1077, paid 10 Nov 21:20 UTC, $1,147.50 ($1,275 − 10% promo; he picked the "raised emboss" option over the $1,150 lean one). 500 × 3x3 in, 32pt duplex soft-touch. **Build per Austin 12 Nov: NO traditional embossing.** Silver hot foil HF-CH-120 (front question, two back lines, edges) + raised spot gloss (sculpture, painting, sparstreet.com), inset from the edges. FRONT_3-EMBOSS plate is out of the package. ~3 weeks from approval. Ships to 7815 Kula Hwy, Kula HI 96790.
- First order. Book (9x12 28pp) is a later order once his team finishes the design.

## Proofs
- v1 10 Nov (raised gloss to the edges: wrong). v2 11 Nov 08:37 UTC (gloss inset; placeholder logo, said "raised emboss": wrong). **v3 12 Nov ~19:20 UTC** (cmd `ac888fc6`, msg `5703ec9e`, emailed:false): real Peppermint wordmark, "How your card is made" = hot foil stamping + raised spot gloss (clear thick lacquer), no embossing; answers his 11 Nov 20:21 UTC text "raised embossed… I thought embossed meant an impression?". **Not approved yet.**
- Plates: FRONT_4 raised UV v02 (Orders Autopilot run 357, v01 clipped 1/8 in above bottom), BACK_3 raised UV v02 (Cowork) and a v03 registered 12 Nov 05:58 (Plate Room); Pressman PASS WITH FLAG 12 Nov 07:31.

## Holdover: done
- Francis keyed at the Quick Ship partner 11 Nov ~09:58 UTC, job J6714099907 (job title carries a typo "PP-2026-0996"). **Shipped 12 Nov 19:10 UTC, UPS 1ZA228041392232384** (UPS Next Day Air Saver by the tracking prefix) to Del Oro Conference Center, Nevada City. He's there until Tue 17 morning. Placed by hand on the partner's site, so nothing came through our API bridge (`vendor_api_jobs` empty); the status came from the partner's emails to info@.
- $80 amendment `b5a9b91d` sent 11 Nov, **unpaid**: https://www.printpeppermint.com/pay/amendment?id=b5a9b91d-cfc9-4d86-a72d-221f92f4eab8
- Root cause: holdover checkbox at `/pay/quote` checkout never charged or recorded (HOLDOVER-SCOPE-1 bug, 3rd case).

## Still to do
1. Austin: text Spar proof v3 (order page) + the tracking + the $80 link.
2. Austin: decide whether the dropped emboss changes the price (paid the emboss tier; lean tier was $125 less before the promo). Default if silent: no change, since the build still has foil + raised gloss.
3. On v3 approval: Orders Autopilot builds the vendor package without FRONT_3 and assigns (recommended: Hank).
4. Rule: `claude/agent-ops/override-2026-11-11-raised-uv-never-to-edge.md` (now incl. "not embossing" + real logo on proofs).
