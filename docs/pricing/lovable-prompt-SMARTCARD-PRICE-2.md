SMARTCARD-PRICE-2 · PVC NFC + plain plastic site prices that make money, one source of truth with quotes. BUILD only, no publish. Run this AFTER CLOSE-LOOP-2 has finished (it moves the NFC ladders into a table in §8; if that table exists, change the prices there; if §8 didn't land, change `NFC_PVC_TIERS` in `src/data/products/nfc-pricing.ts` and its mirror `supabase/functions/_shared/nfc-anchors.ts` and the `BC-NFC-PVC` feed rows). Same DB window rule: stage SQL in docs/smartcard-price-2.pending.sql if outside 06:00–12:00 UTC.

Why (Austin, 26 Oct 2026: "fix the plastic and NFC pricing on the front end of the site so that issues like 1478 don't happen again"): the site sells white PVC NFC at $249 for 100 while our quote engine prices the same build at ~$500, and plain white PVC sells below cost from 1,000 cards. Rule in force since 17 Oct (`override-2026-10-17-smart-card-landed-and-cardmaker.md`): every public smart-card tier clears 2.5× landed; landed = vendor print price + vendor DDP freight to Detroit + $30 fixed + $15 US ground. CARDMAKER is the approved default maker for PVC NFC.

## 1. Cost basis: add CARDMAKER's 21 Oct price list to `smart_card_rates`
(USD per card, ex-works Shenzhen, plus a DDP freight line per quantity; "standard price list" confidence)
- `cm_pvc_nfc_cmyk_front` · White PVC NFC, CR80 0.84 mm, rounded corners, matte, NTAG213, CMYK UV front only, back blank, chip blank: 25 $2.50 · 50 $1.40 · 100 $0.80 · 250 $0.48 · 500 $0.35 · 1000 $0.28.
- `cm_pvc_nfc_cmyk_both_encoded` · same, CMYK both sides, one URL encoded + locked: 25 $2.55 · 50 $1.45 · 100 $0.85 · 250 $0.53 · 500 $0.40 · 1000 $0.33.
- `cm_pvc_nfc_blackcore` · black-core PVC NFC, CMYK both sides, encoded: 50 $1.50 · 100 $0.90 · 250 $0.60 · 500 $0.45.
- DDP freight per order for all three: 25 $30 · 50 $30 · 100 $35 · 250 $45 · 500 $65 · 1000 $115. Store it so `estimate_smart_card` adds it (use the existing freight/DDP mechanism if there is one; otherwise an `extras.ddp_cents_by_qty` map that the estimator reads, with a test).
- Make CARDMAKER the default PVC NFC maker in `estimate_smart_card` and the SMARTCARD-GUARD, so a quote for the site build lands on the same basis as the site.

## 2. New public ladders (site prices; add-on prices unchanged)
Resulting landed on the CARDMAKER basis and the multiple are shown so the tests can check them.

**White PVC NFC, front only, blank chip** (the /business-cards/nfc/nfc-plastic page, "from" line, feed and metadata):
| Qty | New price | Old | Landed | Multiple |
|---|---|---|---|---|
| 25 | $375 | $149 | $137.50 | 2.73× |
| 50 | $395 | (current) | $145 | 2.72× |
| 100 | $450 | $249 | $160 | 2.81× |
| 250 | $595 | $445 | $210 | 2.83× |
| 500 | $795 | $625 | $285 | 2.79× |
| 1,000 | $1,195 | $845 | $440 | 2.72× |
Add-ons stay as they are (rounded corners +$15, encoding +$95, foil +$40, spot UV +$35, PMS +$100/colour). If the page has a 50 tier today, replace it; if not, add it only if the page already lists tiers between 25 and 100.

**White PVC, no chip** (`ladder:plastic:white`, `card.plastic`), firm landed from the 23 Oct audit:
| Qty | New price | Old | Landed | Multiple |
|---|---|---|---|---|
| 250 | $575 | $260 | $229 | 2.51× |
| 500 | $655 | $290 | $261 | 2.51× |
| 1,000 | $1,095 | $370 | $435 | 2.52× |
| 2,000 | $2,095 | $570 | $824 | 2.54× |
| 5,000 | $4,995 | $1,050 | $1,991 | 2.51× |

**Frosted PVC, no chip:**
| Qty | New price | Old | Landed | Multiple |
|---|---|---|---|---|
| 250 | $525 | $380 | $188 | 2.79× |
| 500 | $615 | $410 | $220 | 2.80× |
| 1,000 | $870 | $515 | $335 | 2.60× |
| 5,000 | $3,195 | $1,490 | $1,251 | 2.55× |
Any other plastic tier not listed: the next friendly price (ending in 5 or 95) at or above 2.6× its landed from `smart_card_ladder_audit()`. Plain plastic must never be priced above the NFC price at the same quantity; if a row would be, report it instead of saving it.

## 3. One source of truth for every page string
- Every page "from" line, table, FAQ answer, guide, structured data, meta description and the Merchant feed for these products reads the ladder through one helper. Search the codebase for hard-typed prices of these products ("$149", "$249 for 100", "from $149", etc.) and replace them with the helper. List every string you changed.
- Put the PVC NFC ladder in `sn_price_ladders` (or the CLOSE-LOOP-2 table) so `smart_card_ladder_audit()` covers it; nightly, any tier under 2.5× or any page string that disagrees with the ladder posts one Needs-you item (no repeats).
- The CLOSE-LOOP-2 `public_price_for_build` check now compares quotes with these new prices.

## 4. Don't change
Metal, hybrid, wood ladders (SMARTCARD-PRICE-1 already set them; plain metal is a separate decision), Stripe, checkout, any order already placed or any open quote's saved price.

## Tests
- Ladder rows equal the tables above; every tier ≥ 2.5× on the CARDMAKER/firm landed.
- `estimate_smart_card` for "white PVC NFC, front only, blank chip, 100" returns landed $160 ± $1 using CARDMAKER + DDP $35 + $45 fixed.
- A quote option for that exact build at the site price passes the guard; at $264 it is blocked.
- No hard-typed old prices remain in the changed pages (grep test).

Run the full build and fix until green. Report: files and migrations, the strings replaced, the audit output for all plastic + PVC NFC rows after the change, and a one-line rollback.
