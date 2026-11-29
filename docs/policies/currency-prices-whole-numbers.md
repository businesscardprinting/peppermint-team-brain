# Policy: currency prices are whole, beautiful marketing numbers

**Austin, 12 Oct 2026 (Cowork):** "They need to be beautiful prices, so they need to be rounded up or down to whole numbers. No pennies or cents or anything, and they need to be nice, beautiful marketing numbers."

Applies to every customer-facing price in a non-USD currency, and to USD totals that carry EU VAT: storefront, Buy Now, cart, quotes, quote pay pages, emails, PDFs and invoices.

1. **Totals are whole numbers, always rounded up from the converted amount:**
   - under 1,000: ends in 5 or 9 (45, 49, 95, 99, 125, 129);
   - 1,000–9,999: ends in 45 or 95 (1,245 / 1,295 / 2,495);
   - 10,000 and up: ends in 95 (12,395).
2. **VAT-inclusive totals** (EU consumers, 19% on top) are rounded the same way after VAT is added. Invoices show net = gross ÷ 1.19 and VAT = gross − net, so VAT stays exactly 19% of net.
3. **No decimal per-unit prices** in non-USD currencies; show the whole total for that quantity instead. USD per-unit lines stay as they are.
4. **Charge = display.** Stripe charges exactly the number the customer saw.
5. **Agents writing quotes or messages** in EUR, GBP, CAD or AUD use whole numbers that follow this ladder. They never type a converted price with cents.
6. **USD list prices** are set by Austin. Any USD price that isn't a whole dollar gets reported to him, not changed.

Build: I18N-PRERENDER-1 Part C (send log 12 Oct, `umsg_01m4qcmz9re6wvn5fh7j1n3ztd`), needs Austin's publish. Code: `roundPriceList()` in `src/lib/money/core.ts`, `euConsumerGrossMinor()` in `src/lib/vat/core.ts`.

**Fold:** one dated line pointing here goes into the top block of `claude/agent-ops/standing-overrides.md` (this chat couldn't rewrite that file safely; the board or housekeeper run folds it).
