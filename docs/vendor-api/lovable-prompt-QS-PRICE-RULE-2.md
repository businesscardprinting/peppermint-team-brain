QS-PRICE-RULE-2 · Standard (Majestic) ladders up to Austin's 2.5× rule. New job, not a follow-up. BUILD only, do not publish (Austin publishes). Code/data only: the two Buy Now catalog copies + their tests. No migration, no AI.

## Why
VENDOR-PRICING-FIX-1 (commit `a3381a054`) re-ran pricing with a residential reference address, so worst-case ground went up. Every public STD-* SKU from MAJESTIC-PAGES-1 is now $5–30 under `price_rules.quick_ship` (see `quick_ship_price_book.target_price_cents`). Austin, 24 Oct: "raise the pricing on those to the rule."

## Change exactly these ladders in BOTH `src/lib/buy-now/catalog.ts` and `supabase/functions/_shared/buy-now/catalog.ts` (USD)
- STD-BC-DUAL: 100 → 230, 250 → 300, 500 → 390
- STD-BC-DUO: 100 → 240, 250 → 320, 500 → 410
- STD-BC-PEARL: 100 → 115, 250 → 145, 500 → 190, 1000 → 320
- STD-BC-NATURAL: **250 → 85, 500 → 90, 1000 → 135**. Drop the 100 tier: under the rule 100 and 250 cost the same. Update its comment, feedTiers [250, 500] and the presets if they reference 100.
- STD-AN-PEARL: 100 → 380, 250 → 520, 500 → 730
- STD-AN-NATURAL: 100 → 290, 250 → 370, 500 → 430
- STD-AN-KRAFT: 100 → 240, 250 → 330, 500 → 540
- STD-AN-SUEDE: 100 → 610, 250 → 640, 500 → 690
- STD-AN-EDGE: 250 → 690, 500 → 830, 1000 → 1340
- STD-AN-BLACKEDGE: 500 → 680, 1000 → 1110
- STD-PC-DUAL:
  - base ladder and the 4×6 variant: 100 → 500, 250 → 580, 500 → 750
  - 5×7 variant: 100 → 670, 250 → 720, 500 → 950
- STD-TAG-RSUV: 100 → 210, 250 → 260, 500 → 330
- STD-TAG-DUAL: 100 → 260, 250 → 340, 500 → 430
- STD-TAG-BLACKEDGE: 500 → 310, 1000 → 400

Leave unchanged:
- the staged STD-GC-* greeting cards
- the 5 original Quick Ship pages (raised foil, raised spot UV, painted edge; they already equal the rule)
- every other SKU

## Knock-on
- Every "from $X" derived from these ladders must recompute from the data, never be hard-coded:
  - the "Standard invitations from $…" link on /wedding-invitations and /save-the-dates
  - hub cards, /quick-ship
  - Product/AggregateOffer JSON-LD, the merchant feed tiers, llms.txt price mentions
- Update the majesticPages / buy-now parity tests to the new numbers.
- Add one test: every public STD-* tier ≥ its `quick_ship_price_book.target_price_cents` fixture for that slug/option/qty. The fixture is the table above.

Run the automatic build check and fix until it's clean. Reply with the commit, the files changed and a before → after table.
