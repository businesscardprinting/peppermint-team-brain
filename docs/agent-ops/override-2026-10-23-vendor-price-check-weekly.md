# Override 2026-10-23 (Austin, Cowork 4over API chat): vendor price check weekly, not nightly

"I don't think 4over is changing their prices that often… We could probably check once a week, maybe even once a month."

1. The 4over price refresh (cron 1798 `vendor-catalog-pricing-nightly`, which fills `quick_ship_price_book` from `vendor_product_map`) now runs **weekly, Sunday 14:30 UTC**, one hour after the weekly full catalog sync (1797, Sun 13:30). Changed by SQL `cron.alter_job` on 23 Oct ~09:16 UTC; the job name still says "nightly".
2. It's server-side code calling the vendor API: **$0 AI tokens** either way. Weekly just means fewer API calls and less noise.
3. Monthly is fine too if weekly shows no movement for a couple of months. Revisit then.
4. A price check on demand (agent `price` action) stays available for quotes.
