# BLIND-RELEASE-FIX-1b · Blind ship-from: phone optional inside the US, required for international

BUILD only, **one migration** (inside the 06:00–12:00 UTC window; if it's past 11:30 UTC, park it in `.lovable/pending/blind-release-fix-1b.sql` and tell me). No cron, no AI, no publish. Builds on BLIND-RELEASE-FIX-1 (commit `8bd065a`, not yet published), which made the phone required everywhere. Austin has reversed that rule.

## The rule (Austin, 29 Oct 2026)
"Let's make the phone optional for domestic shipments, and of course we require a monitored or verified return address with a name or business name or both."

A blind ship-from is complete when it has:
1. **company or name** (or both);
2. a **real street address**: address line 1, city, postal code, country, and state/province for US and Canada;
3. a **phone only when the shipment crosses a border**: the ship-from country or the order's ship-to country is not US. US-to-US: phone optional (kept and printed if given).

Why: domestic US carriers don't need a return-address phone. On hand-keyed and API trade-printer jobs the label is bought on the vendor's own account. Trade printers' blind-ship guides ask only for a real, monitored return address. International shipments do need one (customs and the carrier contact the sender).

## Do
1. **SQL `order_blind_ready`** (latest definition is in migration 0535): change the phone test to apply only when `upper(coalesce(blind_ship_from->>'country','US')) <> 'US'` or the order's ship-to address (`addresses` via `orders.shipping_address_id`) has a country other than US. Also require `state` when the ship-from country is US or CA. Keep everything else the same: `_blind_from_complete`, the owners alert, `code: SHIP_FROM_MISSING`, the reason text. Make the reason name the missing fields (same wording as `blindReleaseRefusal`). Rollback: re-create the 0535 definition (put it in a comment at the bottom of the migration).
2. **`src/lib/blindShipRules.ts`**: `blindShipMissingFields(from, opts?: { shipToCountry?: string | null })` asks for phone only when it's international (same test as the SQL), and for state on US/CA. Update the header comment ("phone only for international, Austin 29 Oct"). `isBlindShipComplete` and `hasBlindShipAddress` follow. Every caller passes the order's ship-to country where it has it (card, Release dialog, BlindShipFixLine, server message in `orders.server.ts`).
3. **Picker / card:** the phone label goes back to "Phone (required for international shipments)", with the note "Printed on the label if given." Still prefill it from the ship-to or the order phone when blank, but never block a US save on it. Add a one-line hint under the address: "Use a real address your client checks. Returned parcels go here."
4. **Address check, warn only:** if the vendor bridge's address validation (ADDRESS-GUARD-1 `validate_address`) can run server-side for a US ship-from, run it when staff save the ship-from. If it doesn't validate, show an amber "Carrier couldn't verify this address. Check it before release." with the suggested correction. Never block on it. If wiring that in is more than small, skip it and say so.
5. **Tests:** update the BLIND-RELEASE-FIX-1 tests. US ship-from + US ship-to, no phone → complete. US ship-from + Canadian ship-to, no phone → missing `["phone"]`. Non-US ship-from, no phone → missing `["phone"]`. US ship-from with no state → missing `["state"]`. Add one rollback-only DB test that runs the new `order_blind_ready` on the 3 cases. Full build green.
6. **Check PP-2026-0913** after the migration: `order_blind_ready('c6d44591-30b2-4be8-84de-765f522d620e')` should return `ready: true` if its ship-from still has no phone (US to US). Report the result.

## Don'ts
- No data writes to orders. No change to the blind checklist, triggers or RLS.
- No publish.

## Reply with
The migration name, the 0913 check result, files changed, tests, and the commit.
