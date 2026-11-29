SMARTCARD-PRICE-2b · Amendment to SMARTCARD-PRICE-2 (run it right after that job, same rules: BUILD only, no publish, SQL staged outside the 06:00–12:00 UTC window). Austin, 26 Oct 2026: "make sure we're differentiating between the 4over 20-point plastic and our 30-point custom plastic we do in China in terms of pricing. The 20-point, you can pull the pricing from the 4over API."

## Two plastic lines, never mixed
**A. Quick Ship 20pt plastic (US trade partner, ships in days).**
- Products in the partner catalog mirror (`vendor_catalog_raw`, vendor_code 'vendor_a'), round corners:
  - White 2 × 3.5: 20PTWH-PLWHBC-2X3.5 (d33884d7-388b-4546-ab6d-b69c8a2fdb64); CR80 2.125 × 3.375: 20PTWH-PLWHBC-2.125X3.375 (bab65a34-b036-44ad-8b08-d0726e44534f)
  - Frosted 2 × 3.5: 20PTFR-PLFRBC-2X3.5 (f9c25ba3-4c75-444d-b5d5-b71f0f96adca); CR80: 20PTFR-PLFRBC-2.125X3.375 (8cf8c52d-0cee-4906-8e26-e4ae9f919416)
  - Clear 2 × 3.5: 20PTCL-PLCLBC-2X3.5 (48d03fd8-e624-42f5-840a-1def46fde59a); CR80: 20PTCL-PLCLBC-2.125X3.375 (7993f429-d372-40a3-b373-c412252f49dd)
- Their base prices are NOT in the mirror yet (only ~4,300 of 9,200 products have `baseprices`). Add `vendor_product_map` rows for these six and run the existing partner sync for them (baseprices + optiongroups, live, with the secrets already set) so `quick_ship_price_book` gets rows.
- Price with the standing Quick Ship rule (override 2026-10-17, 4over scope §6): landed = live cost at the highest colourspec for that runsize (plus any required option) + $13.25 worst-case ground, × 1.0825 sales tax; price = 2.5 × landed, rounded UP to $5 steps under $200 and $10 steps from $200. Sell only the runsizes the partner actually runs.
- If a Quick Ship plastic product/page already exists, point it at these rows. If not, add it to the Quick Ship catalog as staged (preview only, not live) and say so.

**B. Custom 30pt plastic (overseas, 0.76 mm credit-card thick, about 3 weeks).** This is what `ladder:plastic:white` / `ladder:plastic:frosted` (CUSTOM_PLASTIC_* in pageLadders.ts) already are. Keep the SMARTCARD-PRICE-2 §2 prices for them. PVC NFC is part of this line.

## On the site
- The plastic hub and both product pages name the line plainly: "Quick Ship 20pt plastic: ships in days" and "Custom 30pt plastic: credit-card thick, about 3 weeks". Thickness, turnaround and the "from" price each read from their own ladder. Quick Ship 20pt will be cheaper than custom 30pt; that's intended, the page explains the difference in one line.
- The "plain must not cost more than NFC at the same quantity" check from SMARTCARD-PRICE-2 applies only inside line B.
- Never show the partner's name, codes or UUIDs on any public page, URL, feed, schema or image name.

## Quotes
- `estimate_smart_card` / the smart-card guard and `public_price_for_build` match plastic by thickness: 20pt standard size, no chip → line A (Quick Ship price book); 30pt / 0.76 mm, NFC, custom shape, foil or anything the partner doesn't list → line B.
- A quote for a line-A build above the Quick Ship price by >15% parks for approval, same as CLOSE-LOOP-2 §3.

## Report
Live partner cost per runsize for the six products, the resulting Quick Ship prices, side by side with the line-B 30pt prices; which page(s) changed; tests; a one-line rollback.
