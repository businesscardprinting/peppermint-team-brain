# QR-2026-1820 · Micah Hermiller @ Posted Social · metal business cards · 00-status

Updated 5 Nov 2026 ~13:50 UTC (Cowork, Austin's chat).

## State: QUOTED, waiting on Micah. Closer owns follow-up from Mon 9 Nov.
- Repeat customer: PP-2026-1008 paid $695 on 4 Nov (200 foil cards, black + white, yellow edges, in production at Hank). PP-2026-0881 sample kit.
- Asked in live chat `2f15f957` (4 Nov 18:12 UTC): matte black metal, slightly rounded corners, yellow logo front, etched back; laser vs chemical etch? File `Posted Social Metal Card.ai` (2 pages, finished vector, 3.5 x 2 in).
- Austin replied in chat 5 Nov 13:25 UTC (spec: stainless base, matte black, etch to steel for contact info, etch + yellow fill for icon). Austin's verdict: one set, 0.5 + 0.8 mm, 25/50/100/200, rounded corners always on metal.
- Quote created by SQL (no `quote.create` command), alternatives mode, sent 13:43 UTC (cmd `d6dce385`, msg `aa284e8f`, email `01a1abf3…`). First send was blocked by the money lint on the word "credit" in "credit-card size"; reworded to "bank-card size".
- Chat ping posted (chat msg `c0e65f8c`). Handoff note + inbox note to quote-closer.

## Prices (on the quote)
| Qty | 0.8 mm (pick) | 0.5 mm |
|---|---|---|
| 25 | $675 | $650 |
| 50 | $835 | $795 |
| 100 | $1,025 | $950 |
| 200 | $1,525 | $1,375 |
- Basis: `estimate_smart_card` landed (cm_steel_fill price-list proxy, medium confidence) × ~2.5. Landed est 0.8 mm $266/$331/$410/$604. Setups ($155) + $45 fixed dominate small runs. Real vendor costs likely lower → sharpen to ~2.8× real landed when RFQs land.

## Deliverables sent
- 2D layout preview v1 (our logo, CR80, R3, spec block), NB Pro hero (both sides on plinth), NB Pro macro (etched yellow icon + steel edge). Local: `/home/claude/micah/` (this session only).
- QA lesson: the icon looked wrong in perspective; warping the true file onto the render (`fix_icon.py`) showed the geometry matched. Use a warp overlay for logo QA on angled renders instead of eyeballing.

## Vendor RFQ PP-MT-2026-1105 (Gmail from info@, ZH first + EN, cc Bailey, reply by email with PDF by Sat 7 Nov)
| Vendor | Msg / thread | Status |
|---|---|---|
| CLF (Michael, sales@clfcard.com) | 1a1abee5d941b302 | sent; asked to itemise freight (carrier, weight, boxes) |
| RFIDup (Jason, jason_rfid@163.com) | 1a1abeed2365afb7 | sent |
| Vigor (Barry, enquiry@vigorsmartech.com) | 1a1abeed78ac50dd | sent |
| Strong Man Golden Card (3001496771@qq.com) | 1a1abeedb91cbf0a | sent; Francis asked to WeChat 13925289292 (Gmail 1a1abef150b28e13) |
- Spec sheet (no customer data, text as grey bars): https://d2ol7oe51mr4n9.cloudfront.net/user_351ha6yt89GsFn7MyJYDu9ug765/977eb1a0-2c80-4fec-bad1-189a39648182.jpg
- "RFI" + "RFIDUP" in Austin's note read as one vendor (RFIDup). CARDMAKER not asked (dropped 5 Nov).

## Next
1. Sat 7 Nov: read the 4 threads, log costs to `cost_observations` + `smart_card_rates`, compare, pick by quality first.
2. If real landed is lower, resend Micah sharper numbers (quote.set_options + quote.resend).
3. Micah answers "one design or several names" → requote as group ladder if several.
4. On payment: proof v1 at CR80, yellow matched to PP-1008's custom yellow (#FDD209), PMS confirmed with the vendor.
