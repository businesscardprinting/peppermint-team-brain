# Beyond Paper: 00-status

## 12 Nov 17:16 UTC: BEYOND-PAPER-1 sent (Austin: "with your picks… send to Lovable")
- Message `umsg_01m78c3v3pfze8s98q2ra7qr2q`, BUILD only, front end + data, $0/day. Prompt text lives in that Lovable message (project space full, prompt file not saved).
- Scope: Products menu Business Cards column → "Paper" (10 existing + Letterpress) and "Beyond paper" (Plastic, Metal, Wood, NFC); "Custom & specialty →" → "All business cards →"; descriptor overflow fix; /business-cards "Start with the material" strip + NFC line; plastic hub hero price line removed; NFC "change the link" copy aligned; guard test.
- Pending: read Lovable's reply (1280×800 fit, strings changed, tests) → Austin publishes in the US-quiet window (Berlin morning), then purge Cloudflare cache.

## Decisions (Austin, 12 Nov: all my picks)
A menu groups · B material strip · C plastic hero price off until 20pt@100 and 30pt@250 are confirmed (VERIFY 1, money gate) · D NFC: Peppermint forwarding links approved in principle; no `/n/` route exists yet, so copy says "point the chip at a short link on your own website" until it's built (fold into dynamic QR manager) · E wood hub split later.

## Audit (12 Nov, read-only clone)
Pages exist and stay: /business-cards, /plastic (20pt vs 30pt), /nfc (metal, plastic, wood), /metal, /wood-eco. Menu source `src/data/productNav.ts`; Materials menu already had Metal/Plastic/Wood/NFC. Mockups: https://claude.ai/artifact/AFWtPvPP8z7HTtXeFNDyp2

## Next
1. Read the build reply; fix anything off. 2. Austin publishes. 3. Confirm plastic prices. 4. Forwarding links + wood hub as their own jobs.
