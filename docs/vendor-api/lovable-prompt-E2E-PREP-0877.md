E2E-PREP-0877 · get PP-2026-0877 ready to send through the production-partner panel (first real API order). New job, not a follow-up. DATA + a small code fix only, no migration. **Do NOT submit, do NOT charge, do NOT email the customer, do NOT publish.** Austin presses Submit himself.

## The order
PP-2026-0877 (`43400ee7-b489-4bd5-9f36-a66eaedcf594`): comp backup cards for Daniel @ Soundtoys (parent PP-2026-0858), $0, `holdover_comp`.
- **2 sets**, 100 each: Walker Allen, Maggie Bombard.
- **Stock and finish:** 20pt soft touch, 4/4, raised clear gloss spot UV on both sides, square corners.
- **Ship to:** the order's shipping address (Daniel, Burlington VT).
- **Print files v01** (already attached to the order as agent upload tickets under `messages/order-43400ee7-…/`):
  - `PP-2026-0877_FRONT_CMYK_v01.pdf` (shared front)
  - `PP-2026-0877_BACK_CMYK_WALKER-ALLEN_v01.pdf`
  - `PP-2026-0877_BACK_CMYK_MAGGIE-BOMBARD_v01.pdf`
  - `PP-2026-0877_FRONT_SPOT-UV-MASK_v01.pdf`
  - `PP-2026-0877_BACK_SPOT-UV-MASK_v01.pdf` (100K = raised gloss)
  - Every PDF is 3.625 × 2.125 in = **1/16 in bleed**, TrimBox 3.5 × 2.

## Do
1. **Print-ready package:**
   - Copy those 5 PDFs into the `production-files` bucket as a new `production_packages` row for this order, plus its `production_files` rows (the panel's `uploadFiles` only accepts files from a published package).
   - Status `published`, label "v01 · API test", published_by_name "Cowork (Austin)".
   - Don't touch any other order's packages.
2. **Bleed fix (code):** `uploadFiles` in `src/lib/vendor-bridge/bridge.server.ts` hard-codes `bleed: 0.125, safe: 0.125`.
   - Read the product's real file requirements (`POST /requirements/products` via `requiredFileReasons`) and send what the files actually have (0.0625 here).
   - Make it a per-call option, defaulting to the vendor requirement, never a guess.
   - Add a test.
3. **Draft job** (`createDraft`, kind `holdover`, for the order), then `updateDraft`:
   - Product: the raised spot UV **both sides** recipe, from the `vendor_product_map` row for `essential-raised-spot-uv` / `uv-sides=both` (vendor product `728706c6-7d2d-4d8e-bef2-3cadadd3e6d0`). Use its colorspec, turnaround and option uuids, and the 100 runsize.
   - `sets: 2`.
   - `ship_from`: the default blind-ship ("Peppermint" at Handy).
   - `ship_to` from the order.
4. **File reasons:** call `requiredFileReasons` and map the 5 files to the reasons the vendor wants for each set:
   - set_001 = shared front + Walker back + both UV masks
   - set_002 = shared front + Maggie back + both UV masks
   - Then run `uploadFiles` (preflight on).
   - Report each file's preflight status, messages and preview link.
5. **Quote:** run `quoteJob` and report:
   - product cost
   - every shipping option with price
   - tax
   - the vendor's production days for this recipe
   Leave `ship_service_code` UNSET so Austin picks it. He needs the cards in Burlington VT by **Thu 29 Oct**: say which services make that if he submits today (Sat), noting that Saturday isn't a business day.

## Reply with
- package id
- job id and vendor order id
- the file → reason map
- preflight results
- the quote table
- what arrives by 29 Oct
- the commit for the bleed fix
- exactly what Austin clicks in `/admin/orders/PP-2026-0877` → "Send to production partner" to submit

Full `bun run build` must exit 0.
