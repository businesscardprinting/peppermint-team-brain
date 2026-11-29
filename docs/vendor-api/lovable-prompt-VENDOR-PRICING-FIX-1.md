VENDOR-PRICING-FIX-1 · the weekly price-book run fails on a bad reference address. BUILD only, do not publish (Austin publishes). Code only, no migration, no AI.

## What happened
Run `ee4ac5f2…` (23 Oct, `sync` mode `pricing`, right after the publish) ended `error` with 84/84 combinations failing: "No ground shipping option returned". Cause:
- `REFERENCES[0]` in `src/lib/vendor-data/sync.server.ts` is `350 5th Ave, New York, NY 10001`. The vendor returns `200` with **no shipping options** for that address (the building's ZIP is 10118). Verified via `shipping_options`:
  - 10001 → `options: []`
  - `350 Fifth Avenue, 10118` → Ground $10.00
  - `1 Centre St, 10007` → $10.00
  - `245 W 17th St, 10011` → $13.25 (residential)
- Every recipe asks NY first, so every recipe failed.

## Fix
1. **Reference addresses** (worst-case ground across them):
   - NY `350 Fifth Avenue, New York, NY 10118`
   - TX `100 Congress Ave, Austin 78701`
   - IL `100 S State St, Chicago 60601`
   - MI `40700 Romeo Plank Rd, Clinton Township 48036`
   - CA `200 N Spring St, Los Angeles 90012`
   - **add a residential one:** `245 W 17th St, New York, NY 10011` (most Quick Ship buyers ship to homes or small offices; it's currently the dearest ground at $13.25)
2. **One silent address must not kill a recipe.** If an address returns no ground option, record a warning for that address (`detail.warnings`), skip it, and price from the others. Fail the combination only if fewer than 3 addresses returned ground.
3. **Log the min and max ground** per point as now (`ground_cents` = max, `ground_min_cents` = min).
4. **Tests:** an empty-options address is skipped with a warning; under 3 good addresses → error; the residential address is in the list.
5. **After the build** (still in the window), run `sync` pricing to completion from your environment. Reply with:
   - per `our_product_slug` × quantity: cost / ground max / target / live site price / status
   - any warnings
   - **flag every live Quick Ship tier where target ≠ live price**, without changing any price (Austin's gate)

Run the full `bun run build` until exit 0. Reply with the commit.
