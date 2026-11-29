# QR-2026-1672 · Gillian @ OtterSec (osec.io) · 4-name black duplex cards · status

Updated 29 Oct 2026 ~14:55 UTC by Cowork (Austin chat).

## What happened
- 28 Oct 18:12 UTC: live-chat request (matte black Colorplan-type 700–750 gsm duplex, silver foil, blind deboss + letterpress, 3–4 names, 100 and 200 each, samples?). Inbox Agent converted it to QR-1672.
- 28 Oct 20:08 UTC: Quote Autopilot sent the first quote by email: 4 names $1,250 @100 each / $1,450 @200 each, 32pt foil-only alt $895. RFQ to Hank (item 6 in Gmail thread 1a1841a0b3fa8c18).
- 29 Oct 14:27 UTC: Francis (his own admin account, not an agent) answered in chat with a single-set price on a different build: 32pt black duplex, blind deboss + letterpress, no foil, size typed as 2.5 x 3, $375 / $450 / "$5625" at 100 / 250 / 500. He didn't know the quote already existed.
- 29 Oct 14:38 UTC: Austin in chat: that price is for one set, group pricing follows by email.

## Shipped (29 Oct)
- `quote.set_options` f114c9df: both options re-laddered to 4 names × 100 / 250 / 500 / 1,000 each.
  - A (our pick) black ~1 mm duplex, silver foil + blind deboss: **$1,250 / $1,550 / $1,995 / $2,995** (per card $3.13 / $1.55 / $1.00 / $0.75). Landed $270 / $470 / $740 / $1,155 → 4.6 / 3.3 / 2.7 / 2.6×. 4×100 held at the price already sent.
  - B 32pt black duplex, silver foil only: **$895 / $1,095 / $1,395 / $2,095**. Landed $220 / $310 / $470 / $790.
  - Cost basis: Hank's 29 Oct answers for close builds (QR1685 3 names black duplex foil + emboss: $185 / $365 / $580 at 100 / 250 / 500 each incl. ship; QR1683 4 × 250 $460; QR1677 single-design 32pt ladder) + ~30% for the 4th name + $30 fixed. Confidence medium.
- `quote.resend` c4ed64b7 (msg 38ae4ec4), 14:52 UTC, email + portal, same two concept renders as 28 Oct (build unchanged). Message: group ladder, foil-only alt, letterpress note (+$95/name), unlimited digital proof rounds, production simulations on her real files, quality guarantee (call → agreed changes → reprint at no cost), FREE sample pack if she sends an address, 3 vs 4 names + date question.
- POSTURE internal note posted.

## Pending
- **Hank:** item 6 (qr1672) still unanswered. The nudge email (new per-name tiers 100/250/500/1,000, 32pt alt, letterpress add-on) was drafted but the send was refused by this session's permission check. Austin or the RFQ listener sends it. Text is in the inbox note of the same date.
- **Gillian:** waiting on name count (3 or 4), files, need-by date, and a sample-kit address.
- **Renders on her real art:** when files arrive, make production simulations from her files; Austin checks them for production accuracy before they go.

## Next step
- If she sends an address: log a comped sample kit (US → Francis to Nicole / Handy). Marketing expense, no charge.
- When Hank answers: compare with landed above; adjust down only if it wins the deal, stay ≥ 2.5×.
- Owner from here: Quote Closer (follow-ups), this file for history.
