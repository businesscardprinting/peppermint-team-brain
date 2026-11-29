# Legacy reorder pilot: 00-status

Started 2026-10-07 (Cowork, Austin), on Spencer Allen @ Tectronics, QR-2026-1315.

## Why
Austin: reorders of pre-Lovable orders come up often. The goal is a portal flow where the customer finds the old order, sees the approved proof, and confirms or changes the art, the ship-to and the quantity. If anything changed, the proofing agents (or a designer, when they decide it's needed) make a new proof.

That only works if the legacy data (Shopify / Woo / older) is clean and has files attached. Today the 15,736 `SP-` orders carry almost no files (48 proofs, 65 files; see `claude/zendesk-archive/00-plan.md` §4). The reorder button copies `quote_requests.specs`, so a legacy reorder comes out empty.

## Pilot 1: Spencer Allen (done 2026-10-07 ~08:05 UTC)
How the data was found:
- **Specs:** in the legacy `order_items.product_name` text (2017 Shopify line: "20 PT Clear-Frosted / Front Only / 1/8" corner radius / 1000"), and in his own Jan 2022 email "Past Order".
- **Vendor and cost:** the 4over confirmation in info@ Gmail, found by searching the 4over job number B2410144738, which 4over keys to our Woo order 13801. $111.58 + $12.61 ground + $10.87 tax.
- **Art:** in Drive, two job folders:
  - `13801_Spencer_Allen_170658` (Jan 2022), with a `Proof` folder and a `Print Ready` folder;
  - `6240_Spencer Allen_94752` (2018), with `Proof`, `Print_Ready` and `Customer_Provided`.
  - The 2022 files are byte-identical to the 2018 ones.
  - Folder name pattern for that era: `{store order #}_{customer name}_{ticket #}`. The store order # matches "Original order #6240" in `orders.production_notes`.
- **Ship-to:** the address row already existed (from his Sep 26 sign-in). I cleaned it and made it his default.

What was written:
- The approved proof (JPG raster) and the print-ready PDF (internal only, a source file) were uploaded to quote storage.
- Both are registered in `files` on legacy order SP-190052 (tags `legacy-import`, `pilot-reorder`).
- Quote sent with the proof attached, the 2.5× ladder (Austin's pick: 100 $220 / 250 $285 / 500 $355 / 1,000 $395), and three checks: is the art still right, is the ship-to still right, and should we fix a typo ("everthing" → "everything").

Hand time was about 15 tool calls. Almost all of it was search and matching that code can do.

## Proposal (not started; needs Austin's go)
1. **Index first, copy later (cheap):** run a server-side job, not agent tokens, that walks the Drive CUSTOMER FILES tree.
   - Parse every job-folder name into its parts: store order #, name, and ticket #.
   - Match each folder to legacy `SP-` orders by order # plus name or email. The Zendesk era joins on the ticket #, as in ZD-2.
   - Register Drive file IDs as `files` rows (`proof` / `production`, tag `legacy-drive`) **without copying the bytes**.
2. **Lazy copy on demand:** when a customer (or staff) opens a legacy order or presses Reorder, copy only that job's proof into storage and show it as a raster preview.
3. **Portal "Same again" for legacy orders:** this reuses the House Accounts flow in `claude/business-accounts/01-plan.md` and PF-1's single reorder path. The customer works through these steps:
   1. sees the approved proof;
   2. confirms "same art" or asks for a change, which goes to a proofing agent who decides whether a designer is needed;
   3. confirms the ship-to;
   4. picks a quantity, which is re-priced at today's rates through a quote;
   5. checks out.
4. **Order of work:** Zendesk archive ZD-1/ZD-2 (the join keys) → the Drive indexer → portal Same again. Pilot on the reorder requests that are already waiting before backfilling everyone.

## Next step
Austin: go or no-go on the Drive indexer (item 1). If go, write the Lovable prompt (plan mode first) and size the Drive tree before building.
