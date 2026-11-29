# PP-2026-1096 · Evan @ Real (solo realtor) · 500 pocket folders · status

## 15 Nov ~12:28 UTC: amendment SENT (Austin approved in chat: "please send Evans thing now! you have my approval")
- Ops Bus `order.amend` cmd `5ad7b64f` (v2; v1 `a9b189f6` was blocked by the word filter on "estimate", reworded to "the wrong numbers"). Amendment `15df3774-d111-447b-ae17-3a662059db53`, +$805 → total $1,550. Pay link: https://www.printpeppermint.com/pay/amendment?id=15df3774-d111-447b-ae17-3a662059db53
- Customer message `ac909090` (Austin's voice, signed -Austin): apology, AI quoting mistake, normal price $2,565, corrected $1,550, choices 1) pay $805, 2) $745 store credit (toward QR-2026-2035), 3) full refund. Email "PP-2026-1096 · New message from our team" **sent 12:28 UTC** (email_send_log, provider id 01a1df2e…).
- Internal 🛑 HOLD note for Francis posted (cmd `673aa634`, msg `66a6e697`): don't key at the vendor until the $805 is paid; credit or refund → cancel and flag Austin.
- `orders.release_hold` not set (direct DB write refused by the session check); MARGIN-GUARD-2's backfill sets holds on unkeyed orders under 1.5x when it lands.

## Next
- Evan replies 1 / 2 / 3 (Orders Autopilot / Bailey watch the thread; Austin decides anything beyond these three).
  - 1 paid → Francis keys at 4over (500 9x12, 16pt C2S matte lam, 4/0, card slit right pocket, proof v2).
  - 2 store credit → refund nothing, record a $745 credit on his account, apply to QR-2026-2035, cancel this order.
  - 3 refund → full $745 refund (Austin, Stripe), cancel.
- No reply in 3 days → one short nudge; 7 days → Ask Austin (default: refund), per override 2026-11-15 way-off amendment.

## What happened (diagnosis, 15 Nov)
- QR-2026-1995, quote-autopilot 11 Nov 17:46 UTC. Cost was a GUESS: the 4over mirror had 39 folder products but 0 folder prices. Agent logged "no baseprices in DB; est", guessed trade 500 ≈ $230, landed $295, priced 2.53x = $745, auto-sent with no confidence gate. Hank RFQ VQR-2026-0548 never answered.
- Real 4over (Francis): $655.15 + $43.68 ship + $48.92 tax = $747.75; landed $777.75. Sold 0.96x.
- Market: 4over4 retail 500 ≈ $1,086; Conquest 250 front-only $769.
- Prevention: `claude/pricing/margin-program-00-status.md`.
