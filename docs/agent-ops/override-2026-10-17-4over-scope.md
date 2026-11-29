# Override 2026-10-17/18 (Austin, Cowork 4over API chat): 4over catalog scope, tax, add-ons, card, 2.5× Quick Ship, Handy return address, admin send module, holdovers

Read with `claude/agent-ops/standing-overrides.md`. Applies to the vendor-API lane, the Orders Autopilot, the Quote Autopilot/Closer and any storefront chat touching Quick Ship (4over) products.

1. **Sales tax:** leave 4over's sales tax in for now. No resale-certificate work yet. Count the ~8% tax as part of landed cost.
2. **No 4over add-ons:** never order 4over's "PDF Proof" or "Sample of Completed job".
   - Confirmed on 18 Oct: test order PP-APITEST-0001 (job X6689211410-001) was accepted without them.
   - API quirk: the `files` block must list `set_001…set_N` even when `skip_files` is true.
3. **Payment:** company Visa ending 7557, visible in `/paymentprofiles` since 17 Oct. It pays for API orders. The Dummy profile (1111) is only for `is_test_order` jobs.
4. **Old key chase:** Austin switches off the "4over API access chase" scheduled task himself. No agent sends key nudges to 4over.
5. **Catalog scope (Peppermint styling on everything):**
   - **Offer:**
     - The whole Majestic line (raised foil, raised spot UV, dual raised, painted edge, edge cards).
     - Foil Worx: this is our standard hot foil line.
     - Cards and stationery: greeting and announcement cards, hang tags, letterhead and stationery, labels and stickers, plastic cards.
     - Packaging (custom boxes and packaging).
     - Print: notepads, booklets and catalogs.
     - The premium card stocks.
   - **Maybe:** OK with Peppermint styling.
   - **Hold for now:** large format.
   - **Out:** commodity paper and merch/signage.
   - **Waves:** 1 = Majestic line; 2 = labels/stickers, plastic, notepads/booklets; 3 = packaging.
6. **Quick Ship pricing = 2.5× landed** (Austin, 17 Oct ~21:30 UTC: "bump these all to 2.5 markup… because we're including ground shipping, proofing and now sales tax").
   - **Landed** = live 4over cost (highest colourspec at that quantity) + worst-case US ground from the live shipping quote (currently $13.25 to CA; $10 elsewhere), all × 1.0825 sales tax.
   - **Price** = 2.5 × landed, rounded UP to whole dollars: steps of $5 under $200, steps of $10 from $200.
   - Ground shipping stays included; upgrades are extra.
   - **Applied in QS-PRICE-25-1 (built 17 Oct, commit c3a2d326, Austin publishes):**
     - raised spot UV front: $145 / $190 / $240
     - raised spot UV both sides: $165 / $220 / $280
     - raised foil front: $150 / $195 / $260
     - raised foil both sides: $200 / $270 / $350
     - Essential Edge Painted: 250 $200 / 500 $250 / 1000 $370
   - The same rule applies to every other Quick Ship / 4over product as its costs are synced.
7. **Quantities follow the vendor:** Quick Ship pages sell only the quantities 4over actually runs.
   - Raised products: 100 / 250 / 500.
   - Painted edge: 250 / 500 / 1000 (the 2,500 tier is removed).
8. **Blind-ship return address = Handy** (Austin, 17 Oct ~21:50 UTC).
   - Every 4over API order ships with `dropship=true` and `ship_from` = company "Peppermint", 23170 Giaoma Ct., Clinton Township, MI 48036, US.
   - Never "Handy Bindery" on the label: fulfillment partners are firewalled.
   - Trade-program blind orders keep using the member's own ship-from.
9. **Admin "send to 4over" module** (Austin, 18 Oct): any paid order can be sent to 4over from the admin by Austin, Francis or Bailey. That includes quote-request orders paid by clients who skip checkout, holdovers and reprints. Manual first; auto-submit is a later switch. Spec: `claude/vendor-api/lovable-prompt-ORDER-BRIDGE-1.md`.
10. **Holdover cards** (Austin, 18 Oct, building on HOLDOVER-1 of 16 Oct):
    - What: $20 per set (per name). 100 × 16pt matte, full colour both sides. The design is simplified to CMYK. Ships in 2–3 days via 4over.
    - Where it's offered: only on custom/studio products with the 3-week turnaround, as an optional add-on next to the turnaround line on product pages, in the cart, and above Pay on public quote pages.
    - A `/holdover-cards` landing page explains the service as a kindness for the wait.
    - Staff can also add a holdover to an existing order and send it to 4over from the admin.
    - Economics note (17 Oct live cost): 100 cards = $8.25 + ~$10 ground + tax ≈ $20 landed, so $20/set is about break-even. The price stays $20 until Austin changes `holdover_settings`.
