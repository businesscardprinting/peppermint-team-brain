# QR-2026-1009 · Leo Daiuto @ Revolt · black metal NFC card, mark + QR only · 00-status

Updated 20 Oct 2026 ~19:32 UTC by Cowork (Austin chat).

## State: READY TO PAY at any size. Two emails sent. The Closer owns follow-up; no new price.
- Leo wrote at 15:36 UTC: "I'd like to move forward … but the quote is expired. What is the minimum order?" Austin replied in the portal at 19:01 ("fixing it, will email").
- **Cause:** the quote was never expired (status `quoted`, public page payable). The "View Your Quote →" button in staff-message emails is a one-time magic link that expires within hours; Leo clicked a 7-week-old one. Rule: `claude/agent-ops/override-2026-10-20-quote-links-never-expire.md`. Fix: QUOTE-LINK-FOREVER-1 (`umsg_01m5dbe8q3ea6bycypyyntfaa4`), needs Austin's publish.
- **Email 1** (19:07 UTC, msg `2ebffc92`, email `01a15ab5`): the direct quote link; my pick 50 for $595; 25/10 offered; brushed metallic-grain finish (his 29 Aug ask); asked where the NFC tap should send people.
- **Email 2** (19:29 UTC, msg `12ffa8d2`, email `01a15acb`): 10 and 25 are now on the quote, check out at any size.

## Pricing (on the page now)
- 10 $395 · 25 $525 · **50 $595 (recommended)** · 100 $720 · 250 $1,320 · 500 $2,420.
- The floor guard (2.5×) refused `quote.set_options` (50 floor $647, 100 floor $955). Austin said "let the guy pay" (~19:28 UTC), so the options were set by SQL on his go. Rollback is in internal note on the quote: old option name, tiers 50/100/250/500 only, Turnaround "15 business days".
- $595 @ 50 ≈ 2.3× est. landed. $720 @ 100 ≈ 1.9× (Austin's original price, left as is).
- Cost basis (medium confidence, `vendor-sourcing-nfc-plastic-metal-2026-09-29.md`): steel NFC fixed design ≈ $3.90/card @50, ~$5/card @25–35, plus air DDP and $45 fixed.

## For production (after payment)
- Finish: brushed black, not gloss. Front: Leo's mark + QR code, laser engraved. Back blank. NFC target: asked, waiting on his answer.
- Files: his 28 Aug SVG + PNG on the request. `image001.png` is his email-signature logo (opened, flag cleared).

## Next
1. Leo pays → Orders Autopilot: proof with the brushed finish noted; get the NFC link if he hasn't sent it.
2. Leo silent → normal Closer ladder; nudge with the direct link only.
3. Austin publishes QUOTE-LINK-FOREVER-1, then re-test: an old magic link with a quote `next` lands on the quote page.
