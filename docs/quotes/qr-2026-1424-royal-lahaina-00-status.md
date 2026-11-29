# QR-2026-1424 · Royal Lahaina Resort (Rhea Garcia) · PO P10430000014352 · status

Updated 18 Oct 2026 ~04:55 UTC, Cowork (Austin chat). Previous: 15 Oct 21:30 UTC.

## 18 Oct: now ORDER PP-2026-0857 (from Francis's invoice quote QR-2026-1487)
- Francis built QR-2026-1487 (intent invoice, assigned to him) with the PO prices: **2,500 Notecards (In-Room) $1,245 + 3,000 Key Card Sleeves $1,765 = $3,010**, no HI tax. He emailed Eric Pali the proforma (bank details) on 18 Oct.
- **Converted on the PO (Austin's call, Net 30 by check):** PP-2026-0857 (order cf749a5f) in **proofing**, production not held, `po_number` set.
  - Payment row 4bb79d78: check, awaiting clearance, expected 17 Nov, booked October as pending.
  - AR case 548f71df: paused to 17 Nov (confirm the deposit in Prosperity or Wise; match by check number and payer).
  - Orders Autopilot handoff: note 4254f5ce.
  - Rule: `claude/agent-ops/override-2026-10-18-po-terms-orders.md`.
- **Price note:** the PO prices were placeholders on 15 Oct. $1,245 for 2,500 notecards is ~1.8× on est. cost (the pick was ≈ $1,650). Austin went ahead at PO prices on 18 Oct. 3,000 sleeves at $1,765 is fine on margin.
- **QR-2026-1424 itself is now a duplicate of 1487.** Close it as merged into 1487/PP-2026-0857 (not done here; left for whoever owns the thread).

## Still open
1. Ship-to on the order: 2780 Keka'a Dr, Lahaina HI 96761 (Francis to add). Delivery on PO 11/13/2026.
2. Ship route: past orders went DHL direct China → Hawaii. Direct is Austin-only (13 Oct rule). Pick: direct + finished-piece photo before ship.
3. Vendor price check with Hank; order by ~22–27 Oct for 11/13.
4. Art: Drive links in the quote/order internal note (notecard 1jLa1YIVS2sKeU5tqejPDRdir4y4TEJNr, sleeves 1JNTlnkz2DyV0koXFgIpiSb68EZKzWZNZ); reuse PP-2026-0065 folders.
5. Check due ~17 Nov (last time ~7 weeks).

## The PO (BirchStreet HTML file, not a corrupt PDF)
- Submitted 14 Oct by Rhea Garcia (Retail, rgarcia1@royallahaina.com, [phone removed]), subject "collateral for rooms".
- Lines: 1 CS Notecard (In-Room) $1,245 · 1 CS Key Card Sleeves $1,765 · subtotal $3,010 + $141.83 HI tax = $3,151.83. Freight $0.
- Delivery 11/13/2026 to 2780 Keka'a Dr, Lahaina HI 96761. Net 30. Highgate T&Cs ($2M CGL, additional insured; certificate on request only).

## History (sell vs Hank)
| Order | What | Sold | Hank print | Freight | Print markup (freight at cost) |
|---|---|---|---|---|---|
| SP-15038 Aug 2023 | 30,000 key card sleeves | $5,899 | not on file | not on file | n/a |
| SP-15634 Apr 2024 | 30,000 key card sleeves | $5,999 | $1,600 | $368 DHL direct HI, 50 kg | 3.5× |
| SP-15887 Sep 2024 | 2,000 amenity env + 2,000 amenity cards + 2,500 notecards + 50 notepads | $5,613 | $2,390 | $833 DHL direct HI, 68 kg | 2.0× |
| SP-16053 Jan 2025 | 5,000 notecards + notepads + amenity cards/env + 1,000 letter env | $7,387 items ($7,771.56 billed) | $3,230 | not on file (est ~$1,100) | ~1.9× |
| PP-2026-0065 Mar 2026 | 5,000 logo notecards | $2,565 | $850 | $440 | 2.5× |
| SP-16330 2025 | 500 business cards | $563 | $250 | $30 | 2.0× |
| Dec 2025 | 250 business cards (Charles Cook) | $650 | $190 | $15 | 3.3× |
Sources: Drive "Live-Hank-Orders-2024-2025" csv, "Hank April 2024", "September 2024 Hank" sheets; QR-2026-0060 internal note.

## Next step
Francis adds ship-to → proof → Hank submission (Austin: ship route) → ship by 11/13 → Austin confirms the check ~17 Nov.
