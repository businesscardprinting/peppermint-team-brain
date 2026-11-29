ADDRESS-GUARD-1 · 4over must never fail silently on an address. New job, not a follow-up. BUILD only, do not publish. Server code + tests. No migration unless truly needed (say so if it is). No AI.

## Diagnosis (verified 24 Oct via `shipping_options` on the live cron host)
4over's `POST /shippingquote` returns **HTTP 200 with `options: []`** whenever the street + ZIP don't validate. There's no error.
- `100 S State St, Chicago IL 60601` → [] · same street with **60603** → Ground $10.00
- `40700 Romeo Plank Rd, Clinton Twp MI 48036` → [] · with **48038** → Ground $10.00
- `350 5th Ave, NY 10001` → [] · `350 Fifth Avenue 10118` → $10.00
- Handy `23170 Giaoma Ct, Clinton Twp MI 48036` → $10.00

Two of our pricing reference addresses had wrong ZIPs, so 168 warnings in run `6b2e1680`. The real risk is customers: one mistyped ZIP on a self-serve order means no shipping options and a stuck job.

## Fix
1. **Reference addresses** (`src/lib/vendor-data/sync.server.ts` `REFERENCES`): Chicago → `100 S State St, Chicago IL 60603`; Michigan → `40700 Romeo Plank Rd, Clinton Township MI 48038`. Keep the other four. Test: all 6 are well-formed, with no duplicates.
2. **One address helper**, server-only, shared by the pricing sync, `shippingQuote` (prices.server.ts) and the bridge (`quoteJob`, `submitJob`, `validateAddress`): `resolveShipTo(address)`.
   - Call `POST /addressvalidation` (it returns `isValidAddress`, `isResidential`, `exactMatch`, or `ambiguous_address` with `Candidates[]`).
   - **Valid + exact:** use it as is.
   - **Valid but corrected, or one candidate:** accept the correction only if the house number and street name are unchanged (ZIP/ZIP+4, city spelling, state case, suite formatting may change). Record `{original, corrected, reason}`.
   - **Several candidates or invalid:** return a typed result `{ok:false, code:"ADDRESS_UNVERIFIED", candidates}`. Never guess.
   - Cache results per normalized address for 24 h (in memory or an existing table) so we don't hammer 4over.
   - **Shipping quote returns `[]` even after validation:** retry once, then return `{ok:false, code:"NO_SHIPPING_OPTIONS"}` with the address echoed. Never let `[]` turn into a vague error.
3. **Bridge:**
   - **`quoteJob`:** run `resolveShipTo` first, store the corrected `ship_to` + `address_check` (original, corrected, residential flag) in the job (existing jsonb columns are fine), then quote. If unverified, the panel shows a clear message with the candidates and three actions: "Use this address", "Edit address", "Ship as entered" (sets `bypass_address_validation: true`, staff only, logged).
   - **`submitJob`:** refuse with a clear error unless the address is verified, corrected-and-accepted, or explicitly bypassed by staff, AND a ship service is chosen.
   - **Customer side:** when a paid order for a vendor-routed (mapped) product is created, run `resolveShipTo` on its US ship-to in the background.
     - If a correction was needed, store it on the order and note it in the order timeline.
     - If unverified, raise one owner bat-signal + Needs-you card: "Check the shipping address on PP-… before it goes to print", with the candidates.
     - Don't email the customer automatically.
4. **Canary:** at the end of every pricing sync run, if any reference address returned no ground, raise ONE owner bat-signal (dedupe per address per week): "4over shipping check failing for <city>". Store warnings as now.
5. **4over reachability:** if `vendorRequest` gets network errors / 5xx for more than 30 min across calls, raise one bat-signal (dedupe per day). Requests already retry; confirm there are timeouts and backoff, and add them where missing.
6. **Tests:**
   - validation outcomes (exact, corrected-accepted, corrected-rejected because the street changed, ambiguous, invalid)
   - `[]` options → NO_SHIPPING_OPTIONS
   - submit refuses unverified
   - canary dedupe

Run the automatic build check until clean. Reply with the commit, files, tests and the exact bat-signal titles. **Don't change prices.**
