# Acrylic & clear wedding invitations (product line) · 00-status

Updated Thu 22 Oct 2026 ~16:32 UTC (Cowork, Austin chat). Owner: this lane. Started from QR-2026-1477 (Katie Cook, UK, her own wedding).

## Austin (22 Oct)
- Go on the product line: "I always wanted to get into that kind of product line … now I think we can." Live pricing + imagery on the front end, optimised for SEO, AIO and LLMs, in our brand voice.
- PVC builds need a custom die ("mold"); the customer pays for it. Offer hot foil on frosted PVC 0.76 mm or clear 1.5 mm, plus 2 mm acrylic with metallic gold ink. Competitor named: RockDesign.
- ~16:30 UTC: window exception for ACRYLIC-INV-1 ("It's fine. Go ahead."), this job only.

## Cost basis (internal only, firewall)
Factory quotes, both from the same card factory (internal name ZF; Lucy): PVC No. 20261016 (16 Oct) and acrylic No. 20261022 (22 Oct). EXW, valid 1 month.
| Build | 250 | 350 | 500 | Tooling |
|---|---|---|---|---|
| 0.76 mm translucent PVC + hot stamping | $228 | $287 | $375 | die $349 |
| 1.5 mm transparent PVC + hot stamping | $228 | $287 | $375 | die $379 |
| 2 mm acrylic, gold printed | $638 | $875 | $1,215 | none |
Freight UPS to Berlin DAP: PVC $109/140/146, acrylic $164/140/243. DDP England also quoted (not used: origin label = firewall). TT fee $25. Landed = factory + Berlin + est. Berlin→UK leg ($45–120, LOW) + $25 + $30.
Second source: Union Smart (Bella) 1.5 mm clear acrylic **with hot foil** 250 = $240, but quoted $1,050 shipping to DE (looks wrong). Clarification sent 22 Oct (thread 1a14b7c93be8e9c2). If real, foil-on-acrylic comes back at a good margin.
Open with ZF (sent 22 Oct, thread 1a1538be6d5bf241): foil on the translucent PVC face (Lucy warned foil won't hold on a matte/frosted surface), R3 corners in the die, acrylic ink type + cast + film, 174M availability, first-piece photo.

## Prices (USD; same on quote and page for now)
| Build | 250 | 350 | 500 | Multiple (cards, excl. die) |
|---|---|---|---|---|
| Clear 1.5 mm + foil (pick), incl. $450 die | $1,675 | $1,945 | $2,245 | 2.68 / 2.64 / 2.62x |
| Frosted 0.76 mm + foil, incl. $450 die | $1,645 | $1,895 | $2,145 | 2.73 / 2.72 / 2.69x |
| 2 mm acrylic, metallic gold ink | $2,345 | $2,945 | $4,095 | 2.53 / 2.53 / 2.51x |
Die billed $450 vs cost $349–379 (passthrough, Austin: customer pays for the mold). Acrylic ink at 500 is above market (Clarity 2 mm ≈ $5.85/pc @250, ink only); it wins only on spec. No 50/100/150 cost yet, so the page shows "Get my exact price" there.

## Shipped today
- QR-2026-1477 requote sent (set_options 7005bc25, resend 94a0d044 → msg eeb8f1a8, emailed). 3 renders. Old acrylic+foil options removed (they sat at ~1.4–1.6x on real cost).
- Vendor clarifications to ZF and Union Smart.
- Imagery: 12 NB Pro (gemini-3-pro-image via ElevenLabs, ~$2.90 total; Higgsfield is at 1.82 credits). Kept 5: three-builds hero ×2, bronze foil macro, gold ink macro, wide page hero. ElevenLabs flow 3rsnuZeyEWWBBm6jpmHR. Rejected: foil drawn as 3D letters (×3), a landscape frosted panel, a wide shot with prompt text on the card.
- ACRYLIC-INV-1 sent to Lovable (`umsg_01m5hf0s0gfqss00eqasm7zpk9`, BUILD, no publish): upgrades the existing `/wedding-invitations/acrylic-wedding-invitations` in place. Prompt: `claude/products/acrylic-invitations/lovable-prompt-ACRYLIC-INV-1.md`.
- 16:10 UTC: Lovable's credits had run out mid-morning, so the queue only reached ACRYLIC-INV-1 at 16:10, outside the window. Lovable saved a memory note (no code) and asked for a window exception for the `product_price_ladders` migration. Parked at 16:15 (`umsg_01m5j6aapdf6ytcbgxcenhdvfc`).
- **~16:31 UTC: GO ACRYLIC-INV-1 sent on Austin's exception** (`umsg_01m5j79jtkfx0rwrnkbfh4j6ek`, wait=false, queued behind a Closing Moves run). Migration + page code in one run; migration additive only; flag OFF, no Stripe, no publish. XLATE-1 stays parked for tomorrow's window.
- Timer `trig_01Y6QHBntbdhHrLFP2XQFS4m`, Fri 23 Oct 06:02 UTC: reads the ACRYLIC-INV-1 result (no resend), sends GO XLATE-1, logs both.

## Research (22 Oct, subagent)
- Our existing acrylic page: "estimate on request", no live price, a thickness list with a duplicate (1/8 in = 3 mm), not top-20 US/UK.
- US volume: "acrylic wedding invitations" 1,300/mo (peaks ~2,400 in Jan), "luxury wedding invitations" 720, "clear wedding invitations" 210. UK: 210 ("acrylic wedding invites" another 210), "perspex" variants ~50.
- Competitors: Clarity & Co (#1 US, 0.5/1/2 mm UV ink, 2 mm $8.09→$5.85 @50→250, rich-result stars), Staples (~$6.70/pc), RockDesign (3 mm only, engrave/UV, no foil, ~5 business days), Lettering by GRG (3 mm, foil, €20/suite, 30–35 days), Picky Bride, Etsy, Cartalia + Polina Perri (UK).
- Gaps we can own: real foil on the panel, live ladder, honest weight/postage facts (2 mm 5x7 ≈ 53 g; a top UK guide claims 150–350 g), launch before the January peak.
- AI answers cite Google Shopping, Pinterest and YouTube far more than retailer pages.

## Pending
1. Lovable result for ACRYLIC-INV-1 (running now, or read by tomorrow's 06:02 timer) → check migration name, seeded rows, JSON-LD and screenshots, then add to the publish queue (Austin's publish).
2. ZF + Union answers → update cost basis; if foil on frosted PVC fails, switch the frosted build to Lucy's "clear PVC with printed frost" or drop it.
3. Costs for 50/100/150 (most weddings are 50–150): ask ZF + Union for those tiers, then put live prices on them (Austin's gate).
4. US landed cost (all numbers above are Berlin/UK route).
5. Katie's answer (date, destination, wording) → Quote Autopilot follow-ups only; Austin owns pricing on this thread.

## Next step
Read the ACRYLIC-INV-1 build result and queue it for Austin's publish. In parallel, ask ZF and Union for 50/100/150 prices and US-hub freight on the next vendor touch; then Shopping feed entry + 3 Pinterest pins + one short video from the kept renders (video needs a stated budget first).
