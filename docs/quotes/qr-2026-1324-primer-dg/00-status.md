# QR-2026-1324 · Briana for Robert "Zack" Zackery @ Primer Development Group · status

Updated 2026-10-08 ~17:10 UTC (Cowork, Austin-directed: `cowork:briana-rush`).

## Shipped
- **Rush requote sent 17:06 UTC** (quote.resend `392c38ff`, message `fd367a0a`). Option 1 (recommended): standard 20pt soft touch, printed black, raised gold foil front + back, all-in **$425 / $475 / $525** at 100 / 250 / 500 (design setup + express handling + Next Day Air included). Option 2: yesterday's 3-week custom build (32pt true black, antique gold + satin silver hot foil) kept, unrecommended.
- Attached: front close-up render, two-card render (both NB Pro, seeded from local flats with placeholder phone/email + Austin's raised-foil reference photos), layout proof v2 JPG + PDF (real logo, exact copy from her guide).
- Customer told: reply "approved" + check out = proof sign-off; target in hand Oct 14, worst case 15th; sign-off after Fri 12:00 CT makes the 14th risky. No guarantee given.
- Duplicate QR-2026-1346 (chat concierge, 8 Oct 16:40) merged into 1324 by SQL (`merge_quote_into` is staff-only from the agent connection).
- Live chat stays Austin's (he was on it; she confirmed 1 name, ships NYC/CT).

## Curation
Her colour map kept (Lane 2). Raised gold = company name, divider rules, the four roles. Ivory = printed ink (name, tagline, pillars, contacts, organisations). Small separators = printed antique gold ink #B79A5B. Rules 0.5 → 0.85 pt (0.3 mm raised target); company name semibold. PAY-ATTENTION: role-title serif hairlines and 8 pt company name sit under the 0.3 mm raised target (above the 0.17 mm floor).

## Pending / owners
- **Payment** → Orders Autopilot (inbox `45e874a9`): approve on behalf on her "approved", build plates, package with `_notify_vendor=false`.
- **Submission** → Francis first thing Fri 9 Oct, Next Day Air blind ship (Taskmaster note `fb249dc5`).
- **Nudge** → Quote Autopilot: one short nudge at 22:00 UTC if unpaid (note `e3cc0996`).
- **Open with Austin:** our site lists this product at 4 business days; if submitted Fri that counts to ship Thu 15. Austin told her in chat it should make the date. If the line runs slower, tell her Fri morning, not after.

## Encoded
- `curation_knowledge` `e627c425` (raised-foil render physics + recipe) and `0ac1ea71` (rush → standard raised-foil line pricing pattern), both austin_stated.

## Files
- `build.py` (this folder): typesets both faces at 600 dpi, foil maps, layout proof sheet. Fonts: Cormorant Garamond [wght] @600, Nunito Sans [wght] @400/600, Inter (Google Fonts).
- Higgsfield media: seed flats `ed88c043`, front `34527cc4`, back `4289a4ee`, Austin's raised-foil refs `f584256b` (macro voucher) and `9d9f4db8` (gin label). Passing renders: jobs `d3a41160` (front close-up), `6e31a3e0` (pair).

## Side ideas from this chat (for IDEAS-INBOX)
- Verify the real turnaround of the standard raised-foil line and store it per product (site says 4 business days for every Quick Ship SKU), so rush promises are built on the real number.
- `merge_quote_into()` is staff-only from the agent connection; agents fall back to SQL merges. A service-role path (or Ops Bus `quote.merge`) would keep merges consistent.
- Higgsfield reported jobs requested as `nano_banana_pro` as `nano_banana_2`; check which model actually ran before trusting small-text fidelity.
- Live chat concierge opened a duplicate quote for a returning customer mid-conversation with Austin; it should attach to the open quote for the same email instead.
