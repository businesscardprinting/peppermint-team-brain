# Print.com lane — status (opened Sat 17 Oct 2026)

**Owner:** Cowork chat "Print.com API integration" (Austin). Parent lane: `claude/vendor-api/00-status.md`. 4over runs in its own chat. Don't start a parallel Print.com import, pricing or order bridge; hand off here.
**Engineering reference (brain repo):** `docs/vendors/printcom/` → `01-api-reference.md`, `api-docs/` (all 58 developer.print.com pages), `tools/printcom.py` (read-only), `02-catalog-curation-seed.csv` (1,039 products tagged keep/maybe/kill).

## 17 Oct — key verified (read-only)
- Austin pasted a fresh key in chat. It works on live `api.print.com` with header `Authorization: PrintApiKey <key>`. **`Bearer <key>` returns 401**, so CATALOG-MIRROR-1's Print.com adapter must use `PrintApiKey`.
- The key is not stored anywhere in the project or repo. Next step is Lovable secret `PRINTCOM_API_KEY`. Rotate it at app.print.com/account once stored, since it passed through chat.
- **Coverage:** 30 countries = EU-27 + CH, GB, MC. No US, no Norway.
- **Catalog:** 1,039 active products. About 76% is off-brand (merch 290, textile 171, interior 135, outdoor 101, material samples 95).
- **Production sites:** luxe cotton cards from Belgium; standard cards from the Netherlands.
- **Account:**
  - 7 past orders, paid per order by card (`psp`). API orders would wait in WAITINGFORPAYMENT.
  - No VAT number on the account, so 19% German VAT is added to every order.
  - Default sender: Austin Terrill, Frankenstrasse 4, 10781 Berlin.
  - An account discount of about 8% already shows in prices.

## Key costs (net EUR, today)
- **Luxe card, cotton 600 g, letterpress 1 PMS:** 50 = 218.23, 100 = 234.44, 150 = 258.77.
  - Gold foil instead of letterpress: +€18. Metallic edge: +€54.
  - Cotton 900 g, letterpress front + foil back, 100 = 441.63.
  - Max 150 copies, 1 design.
- **Standard 350 g, soft-touch both sides, gold foil front:** 100 = 72.13, 250 = 85.72, 500 = 116.40, 1000 = 172.95.
- **Layered colour-core card 750 g:** 100 = 119.83, 250 = 173.54.
- **Luxe A6 flat card (invites), cotton letterpress, 100:** 322.21.
- **Shipping:**
  - DE €6.75–6.95, FR €9–12, ES/IT/PT/SE €14–18, GB €14, CH €23–60.
  - Luxe ordered Sat delivers the Wed after next (about 7 business days). Standard delivers about 5 business days out, or 4 with `urgent` (+€10.58).
- **Price drift:** the 5 Oct test showed €159.91 for 100 cotton letterpress cards, against €234.44 today. The mirror's ±5% cost alert matters.

## Proposal for Austin (discussing 17 Oct; nothing sent to Lovable yet)

### Curation
- **Keep** (23 SKUs in 6 families):
  - luxe cotton cards (letterpress, foil, edges)
  - luxe flat cards (invites and notes)
  - layered colour-core cards
  - premium business cards (premium stocks with foil or soft-touch only)
  - stationery suite (letterheads, envelopes, compliment cards)
  - small-brand packaging kit (magnetic boxes, pillow boxes, luxury bags, tissue, printed tape, mailer boxes, sticker rolls, hang tags)
- **Maybe:** 36 SKUs.
- **Kill:** the other 980.
- Names: house names only, with no vendor or mill names. Open question for Austin: whether to show paper-mill names like "Gmund".

### Price
- Formula: (Print.com net cost + flat €15 EU shipping allowance) × category markup, rounded to whole euros.
- Suggested ladder:
  - luxe 2.5×
  - premium standard cards 3×
  - layered 2.75×
  - packaging 2.5× (recurring, priced to win)
  - labels 3×
- Floor stays 2×. Self-serve sits slightly under custom quotes.
- One EU price everywhere, standard shipping included. CH is quote-only or carries a surcharge. GB is included.
- Express is offered only where the vendor can actually speed it up (standard line), suggested at +€40.

### Shipping
- Always blind:
  - `senderAddress` = Print Peppermint with a Berlin return address.
  - `stickySlipImageUrl` = our logo.
  - Shipment email = our ops address, so carrier mails never reach the customer.
  - We send our own branded tracking email from the webhook's trackUrl.
- Show a live "arrives on" date at checkout from shipping-possibilities, plus a 1-business-day proof buffer.
- Before launch: one paid blind test order to inspect box, slip, label and carrier emails.

## Gates for Austin
1. Payment terms. Ask Print.com for invoice terms or SEPA direct debit for the API account; without it, every order needs a manual payment-link click. (Money)
2. Put the Peppermint VAT ID (USt-IdNr) on the Print.com billing profile.
3. Markup ladder and the EU shipping allowance. (Pricing rules)
4. Return address and sender name for the packing slip.
5. Blind test order, about €230 + VAT. (Money)
6. Optional: staging account from Print.com (joris.peters@print.com) for safe test orders, and a dedicated API user.

## Next
- After Austin's answers:
  1. Store `PRINTCOM_API_KEY`.
  2. Send CATALOG-MIRROR-1 with the auth fix.
  3. Build a curation sheet (Sheets) with real cost ladders for the kept families.
  4. Send PRINTCOM-PRICE-1 (server-side pricing plus live delivery dates).
  5. Send PRINTCOM-ORDER-1: order bridge in shadow mode, webhook, tracking write-back, `deDuplicationId` = our order id.
