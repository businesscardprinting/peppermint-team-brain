# PP-2026-0871: holdover for PP-2026-0798 (Brian @ Premiere Printing): status

Owner: Cowork (Austin chat, Tue 20 Oct 2026 ~18:00 UTC). Then: Francis keys it Wed morning; Orders Autopilot watches 0871 like any order.

## Why
PP-2026-0798 (500 · 32pt silk laminate · spot UV F+B, Acento Real Estate Partners, trade client Brian Hall) was promised to ship Oct 20–23 (12 Oct message). Francis posted a new window of Nov 3 on 20 Oct. Brian's client needs cards this week. Austin asked for holdovers and, as a test, for an agent to build the files and place the 4over order.

## Shipped (20 Oct)
- Holdover child **PP-2026-0871** created with `holdover_comp` (staff, "Austin (via Cowork)"): 1 set (Andrés González), 100 · 16pt smooth matte · 4/4, comped, UPS Ground default. A draft proof was seeded from parent proof v1 and Francis got the system alert.
- Print files built from approved plates v01 and attached to 0871 (agent upload tickets):
  - `PP-2026-0871_HOLDOVER_FRONT_CMYK_v01.pdf` and `PP-2026-0871_HOLDOVER_BACK_CMYK_v01.pdf`: 3.625 × 2.125 in (1/16 in bleed = 4over spec), vector, no fonts or images.
  - Changes vs the approved art: spot UV dropped; the front 3/3/2/0 CMY ground was recoloured to 0/0/0/0 (paper white), because a 3% tint prints blotchy on a gang run. Recoloured the operator, no content streams dropped. Pixel diff: only ground pixels changed (10 edge px of 10,638 solid-ink px). Navy 100/87/42/52 = 280% TAC, kept.
  - `PP-2026-0871_HOLDOVER_proof_v01.jpg`: front + back preview.
- Internal notes on 0871 (`b389ad36`) and 0798 (`dc2ccacf`). Email to Francis (Gmail `1a15a74a71fe2051`) with links, recipe, ship plan.
- Nothing sent to Brian. Francis claimed the 0798 thread at 06:22 UTC, so he owns the customer note.

## 4over API test: not possible tonight
- The bridge is built: `vendor_api_jobs`, `vendor_api_settings` (caps $300/job, $500/day, test_mode off, Handy blind ship-from) and the `/api/public/vendor-order-bridge` route with its 2-hourly poll cron.
- **Blocker:** `FOUROVER_PUBLIC_KEY` / `FOUROVER_PRIVATE_KEY` are not in Lovable Secrets. `vendor_sync_runs` shows "skipped_secret_missing" on 18, 19 and 20 Oct. The catalog mirror is empty (0 price points, 0 product map rows), so the bridge can neither quote nor submit.
- The keys exist nowhere else an agent can reach (brain repo `tools/fourover.py` reads env vars only). That's correct; they belong in Lovable Secrets, not in a chat.
- Answer to Austin's question: nothing needs integrating per chat. Any chat in this project can drive the bridge through the website's database and route. It just needs the two keys in Lovable once.

## Pending
- **Austin:** paste the two 4over keys in Lovable → Project Settings → Secrets; publish if the admin "Send to production partner" panel isn't live yet. The next nightly sync (13:30 UTC) fills the catalog.
- **Francis (Wed AM):** key 0871 at 4over (fastest turnaround; UPS Next Day Air if Ground lands after Fri Oct 23; ship to Brian, 15928 Derwood Road, Rockville MD 20855; blind from Peppermint, Clinton Twp), post the job # on 0871, and tell Brian it's coming with a one-line apology for the slip.

## Next step
Once the keys are set: re-run this exact holdover through the bridge as the first real API order (or the next one), then flip holdover children to the one-button "Send holdover".
