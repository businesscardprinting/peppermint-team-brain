# BLIND-RELEASE-FIX-1 · Blind-ship orders can't be released: the card saves a ship-from with no phone, the release gate refuses it with the wrong message

BUILD only. Front end + server message text. **No migration, no cron, no AI calls, no publish.** Do not change `order_blind_ready` or any SQL; if you think SQL must change, stop and say so.

## What staff see (Francis, 29 Oct, PP-2026-0913)
1. Francis turned on Blind shipping on PP-2026-0913 and typed the ship-from in the Blind shipping card (name, address, city, state, ZIP, country). The card accepted it and saved.
2. He keyed the job at 4over and pressed **Release**. Release is refused with: "Not released: ship-from missing. Add the trade member's return address in the Blind shipping card, then release."
3. The address IS there, so the message reads as a bug. He gave up ("I can't release order with white label").

## Root cause (checked in code + live DB)
- Server gate: `order.release` → `requirePaidForSubmission` (`src/lib/ops/orders.server.ts`) → SQL `order_blind_ready` (migration 0535 TRADE-BLIND-3). It requires `_blind_from_complete(blind_ship_from)` **and a non-empty `blind_ship_from.phone`**, always (US too). Live: `order_blind_ready('c6d44591-…')` → `ready:false, code SHIP_FROM_MISSING`; `_blind_from_complete` → true. Only the phone is missing.
- Client: `isBlindShipComplete` (`src/lib/blindShip.ts`) does **not** require phone, and `BlindShipPicker.tsx` labels the field "Phone (required outside the US)", so the card lets staff save a ship-from the release gate will never accept.
- The refusal text says "Add the trade member's return address", never "phone", so nobody can tell what's missing.
- Other open blind orders saved the same way (no phone): PP-2026-0803, PP-2026-0786 (released before TRADE-BLIND-3, so not stuck today, but any re-release will fail).

## Fix
1. **One definition of "complete".** `isBlindShipComplete` requires a phone (same rule as `order_blind_ready`). Add a small pure helper `blindShipMissingFields(from) → string[]` (e.g. `["phone"]`, `["company or name", "postal code"]`) and use it everywhere completeness is shown. Unit tests: US ship-from without phone → incomplete, missing `["phone"]`; full → complete.
2. **Blind shipping card / picker:** phone label becomes "Phone *" (required, used on the carrier label). Prefill phone (and company if empty) from the order's ship-to address, then `orders.phone`, when staff open the form and it's blank. If a saved ship-from is incomplete, the card shows an amber line naming the missing fields ("Missing: phone. Release will refuse until it's added.") with an inline input to add it, plus the existing "Use the ship-to address" action.
3. **Release refusal message:** `order_blind_ready` already returns `code: SHIP_FROM_MISSING`. In `ShipWindowPanel.tsx` ReleaseDialog (and any other caller that shows this refusal, e.g. the Print files / vendor-release paths that run `requirePaidForSubmission`), compute the missing fields client-side from the order's `blind_ship_from` and say exactly what's missing: "Not released: the blind ship-from has no phone. Add it in the Blind shipping card (or use the ship-to address), then release." Keep the existing "Use the member's own address" toast action, renamed "Use the ship-to address as ship-from".
4. **Pre-check in the dialog:** when the order is blind and the ship-from is incomplete, show the missing-fields line at the top of the Release dialog with the inline phone field / "Use the ship-to address" button, so staff fix it before pressing Release instead of after a refusal.
5. Wording: say "Blind shipping" / "ship-from", not "trade member" when the order has no trade account (0913 has none).

## Tests
- Pure tests for `isBlindShipComplete` / `blindShipMissingFields`.
- Component test: ReleaseDialog on a blind order whose ship-from lacks a phone shows the missing-phone line and the inline fix; with a phone it doesn't.
- Build green. Report the commit and the files changed.

## Don'ts
- No change to `order_blind_ready`, triggers, RLS or the blind checklist.
- No data writes. Staff fix the live orders from the card.
- No publish.
