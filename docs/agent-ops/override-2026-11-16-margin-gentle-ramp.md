# Override 2026-11-16 (Austin, Cowork): **margin guard ramps up gently; it never jumps overnight**

Austin (16 Nov): "we need to perhaps relax the margin guard rules a little bit ... it can be a slow move in the right direction to protect profit while not killing conversion and UI/UX ... It doesn't have to be a crazy strict jump from one day to the next ... We don't want to cause more problems than we fixed." He picked the gentle ramp. Also: "please send veto anyways" (QR-2026-1972, 500 @ $625 honoured as promised).

Amends `override-2026-11-15-real-cost-market-floor-call-first.md` §1 (the 2.5x stays the TARGET, not the block). Read with `override-2026-11-16-money-path-stability.md`.

1. **Target 2.5x true landed; hard block only below the hard floor, starting at 1.8x.** Agents price to the target and the customer-read bands as before. Between 1.8x and 2.5x the quote sends with an amber flag and a one-line reason in POSTURE (promised price, competitive comp, strategic account, real cost not in yet). Below 1.8x: agents stop; Austin can override (loss-leader tick + reason).
2. **The hard floor rises +0.1x every 14 days**, automatically and server-side, only if quote-to-paid conversion held (≥ 90% of the prior 28 days). Cap 2.2x. It never steps down by itself; Austin moves it by hand.
3. **Real cost beats the model.** A vendor or Cowork landed cost on the tier wins over the smart-card estimate model; a model-only result is amber, never a block.
4. **Price-list (ladder) raises: at most +15% per month per tier.** Bigger gaps close over several months. Quick Ship / Standard still untouched without Austin.
5. **Customers are never blocked** by any of this (money-path law). Agents never tell a customer about margins.
6. **Promises stand.** When an agent or Cowork has already told a customer a price, it is honoured even if it lands in amber; only below the hard floor does it go to Austin, and the default is to honour.

Build: MARGIN-RAMP-1 (`umsg_01m7hz6ncvebztd8fm316k00bm`, 16 Nov). Until it is published, the live code still blocks agents below 2.5x (`floors.ts`) and the smart-card guard below 2.5x of its model.
