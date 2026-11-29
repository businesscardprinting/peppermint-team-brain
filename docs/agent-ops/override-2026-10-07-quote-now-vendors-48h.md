# Standing override 2026-10-07 (Austin, Cowork, on QR-2026-1295 Jeremy @ UNKANIVALI): **quote now from our own data; vendors get 24–48 h; special-order foil is priced in**

Austin, 7 Oct 2026: "Usually we like to have quotes a little quicker than that, within 24 to 48 hours… I got tired of waiting for vendors. I'd rather just get some data together and take a risk and quote it out already. The longer you wait, the more opportunity you give the client to ask for quotes from other vendors and change their mind… We can put a little padding in there… If we're off a whole lot, then we have to come back to the customer… 'that quote was made by AI in an automated way. After we inspected your artwork more, we caught something, and we need to approach it differently.'" / "We're probably going to have to buy a custom roll from Chenhui… our cost is probably $40 to $50… at least $75 to $100 should be the specialty foil." / On leaving Mexico and Turkey out of an RFQ round: "That's not a bad idea" (to include them).

Applies to Estimating (Quote Autopilot, Cowork quote chats), every vendor RFQ round and its listener. Wins over older text that waits on a vendor before quoting.

1. **The customer quote never waits on a vendor.** Price from the cost book (`cost_observations`, rule 14), Hank's past orders, online/Alibaba research and judgment. Add a small, stated padding for the low-confidence parts (write it in POSTURE). Send.
2. **Vendor RFQs ask for a rough number within 24–48 h** (state the UTC deadline). The listener nudges once at the deadline.
3. **Reprice only when the vendor lands far off.** Down ≥10% → reprice down if it helps close. Way up → requote honestly: the first quote was automated, a closer look at the artwork changed the approach. Small misses are absorbed by the padding. Austin accepts losing a customer over this.
4. **Special-order materials are priced in.** A custom foil roll (e.g. a Chenhui clear holographic special order, cost ~$40–50) adds **$75–100** to the customer price. Same logic for any job-specific material buy: real cost × ~2.
5. **RFQ rounds don't drop regions without a concrete reason** (Mexico and Turkey included by default); write any exclusion reason in the status doc.

Encoded: `curation_knowledge` sources `austin-cowork-2026-10-07-1295`, `-1295b`, `-1295c` (austin_stated, active); `feedback_events` rule_candidate on QR-2026-1295.

Worked example: `claude/quotes/qr-2026-1295-unkanivali-00-status.md` (route C requote built from the cost book before any vendor answered; RFQ follow-up with a 48 h deadline; Mexico + Turkey added).
