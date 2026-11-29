# Vendor delay make-good (proactive outreach + gesture ladder)

Owner: Austin. Written 2026-10-05 (Cowork), from Austin's brief on the China National Day shutdown: "We need to reach out to all of them ... be proactive instead of reactive, and then we catch them in a better mood than if we wait till the last minute." / "You're authorized to preserve the relationship but also minimize our costs ... each situation may be unique." Worked case: `claude/orders/golden-week-delays-2026-10/00-status.md`.

## When
Whenever a vendor shutdown or slip (factory holiday, press down, a QC redo) will push a paid order past its ship window, or past it again, message the customer **before** they have to ask. Do it once, for every affected order, as soon as we know.

## What to say
- One real reason in one clause. For overseas factory holidays, say the press floor is on a scheduled shutdown for maintenance and retooling (Austin: this is true). Never name China, the holiday, the vendor, 4over or the hub.
- If the order was already late before the shutdown, own it in one line ("already running behind, that's on us").
- Give a new estimate as a range ("ships from us around …"), never an in-hand guarantee, and **a date by which we confirm it**. Keep that promise.
- End with one question (a need-by date, an address check, or "want the temporary set?").

## Gesture ladder (cheapest thing that actually helps; one per need, don't pile on)
1. **No cards yet and late:** an opt-in free holdover set. That's 100 flat-printed cards in the same design, made at 4over and blind-shipped, ~$40 cap. Opt-in, so it only costs when they need it.
2. **Window missed by 5+ days:** UPS Next Day Air on the house when it ships. Use 2nd Day Air for bulk or heavy shipments.
3. **Reprints or repeat let-downs:** photos before it ships (free; the hub holds the box until we OK it), plus a single-use 15% thank-you code for the next order (Stripe promo locked to the customer, 6 months; precedent HEATHER15).
4. **Cross-border:** the code only.
5. **Big accounts:** photos + upgraded shipping + a holdover for anyone named + a call link. No % code on large tickets.
- Never a refund or cash credit for a delay. One discount per order. Codes and upgrades are logged on the order (internal note) and in `admin_coupons`.

## Keep the team in the loop
- The vendor gets one status email (specs and order numbers only) with a priority order and an answer-by date, nudged per the 2026-10-05 standing override.
- The hub gets the photo and hold list plus the shipping upgrades.
- Francis gets the full list of what each customer was promised and owns holdover "yes" replies.
