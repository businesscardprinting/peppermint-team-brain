# NFC-SPEC-1 · Record NFC chip programming on every NFC quote option and order (BUILD only, no publish)

## Why
Austin, 29 Oct: for every NFC job we must record **who programs the chips (us or the customer) and what goes on them**, so the team knows now, the customer sees it, the vendor gets it, and a reorder starts from it. Today this lives only in free-text option specs ("NFC: …"), so nothing checks it, the vendor packet doesn't carry it reliably, and reorders lose it. House default (override 2026-10-29): **we pre-program, lock and tap-test every chip, included in the price.**

## Constraints
- BUILD only. Don't publish.
- **No schema migration needed:** store the data as a JSON object inside the existing JSON (`quote_requests.options[n].nfc`, then `order_items.product_options.nfc`). If you find a real reason for a column, don't apply it now (it's outside the 06–12 UTC window): write it to `.lovable/pending/nfc-spec-1.sql` and say so in your reply.
- Don't touch pricing. Programming stays included. Our cost book already carries it (`smart_card_rates.encode_per_card_cents` / `smart_card_settings.encode_default_cents`).
- Firewall: customer-facing views never show vendor names or costs.
- Reuse existing spec components and styles. No new design language.

## Part 1 · The data shape
Add a shared TypeScript type + zod schema `NfcProgramming` (one module, imported everywhere):

```ts
{
  programmed_by: 'peppermint' | 'customer' | 'none',   // default 'peppermint'
  content: 'single_url' | 'unique_urls' | 'vcard' | 'other' | 'tbd',
  description: string,        // plain words, e.g. "20 links on hibobbie.com/green/01–20, one per card"
  url_list_ref?: string|null, // file ref (bucket/path) of the customer's URL/CSV list when we have it
  url_count?: number|null,
  lock: boolean,              // default true when programmed_by='peppermint'
  tap_test: boolean,          // default true
  chip?: 'NTAG213'|'NTAG215'|'NTAG216'|'other'|null,
  uid_report_ref?: string|null, // vendor's UID→URL list after production
  status: 'awaiting_links' | 'links_received' | 'programmed' | 'verified', // default 'awaiting_links'
  notes?: string|null
}
```

**NFC detection helper** `isNfcOption(option|item)`: true when the option or item name or specs mention NFC / tap / chip, or the product type is an NFC/smart-card product. Reuse whatever product typing exists.

## Part 2 · Quotes (admin + agents)
1. **Admin quote option editor:** when `isNfcOption`, show a compact "NFC programming" panel.
   - Fields: programmed by (segmented control, default *We program*), content, description, URL list upload (the existing upload component; store the ref), lock and tap-test toggles, chip.
   - Prefill from the option's free-text "NFC" spec line when it's empty.
2. **Ops Bus `quote.set_options`:**
   - Accept an optional `nfc` object per option and validate it with the shared schema.
   - When an NFC option has no `nfc` object, save it anyway, but add a non-blocking warning to the result (`warnings: ['nfc_programming_missing']`) and fill the default (peppermint / tbd / lock / tap_test).
   - Never block a send on this.
   - If the worker is a SQL function, put the change in `.lovable/pending/nfc-spec-1.sql` instead and tell me.
3. **Customer quote page** (`/quote/:id`): under the option's specs, one plain line:
   - *We program:* "NFC: we program and lock every chip with your links, tap-tested before shipping. Included."
   - *Customer programs:* "NFC: chips arrive blank and unlocked; your team programs them."
   - Then the description line, if one exists. Nothing technical beyond that.

## Part 3 · Orders, vendor, reorder
1. **Quote → order:** when an order is created from a quote option, copy `nfc` into `order_items.product_options.nfc`. Backfill on read: if an NFC item has none, derive it from the quote option or default it. Don't write a mass backfill.
2. **Admin order page:** an "NFC programming" card on NFC items.
   - Shows the fields, editable by staff.
   - A status stepper: awaiting links → links received → programmed → verified.
   - Upload slots for the URL list and the vendor's UID report.
   - A **Needs attention** chip when `programmed_by='peppermint'`, content is `unique_urls` or `tbd`, there's no `url_list_ref`, and the order is paid. That's the "we still need the links" reminder. Surface it in the existing My queue / attention lists if there's a simple hook; otherwise only on the page.
3. **Customer order page / portal:** the same plain line as on the quote, plus "Links: received ✓" or "We still need your link list" with the existing upload control, so the customer can send the CSV there.
4. **Vendor packet / production message / production plan:** add an NFC block to the spec text the vendor sees:
   - chip
   - "Encode one NDEF URI per piece from the attached CSV, in order"
   - lock yes/no
   - 100% tap test
   - send the UID→URL list back
   - "Ship blank and unlocked" when `programmed_by='customer'`.
   Attach the URL list file to the vendor message when present. Specs only: no customer contact details.
5. **Reorder:** when a reorder or duplicate is created from an order, carry `nfc` over and set `status='awaiting_links'`. Show a choice on the reorder screen: *Same links as last time* (copies `url_list_ref`) / *New links* (clears it).

## Part 4 · Tests + reply
- Unit tests:
  - the schema (defaults, validation);
  - `isNfcOption`;
  - `quote.set_options` adds the warning and the default;
  - quote → order copy;
  - reorder carry-over;
  - vendor spec text includes the NFC block.
- **Your reply should list:** files changed, where each surface shows the block, any pending SQL file, and confirmation that no pricing or customer-facing vendor data changed.
- Seed check: QR-2026-1654 (Bobbie, 20 green hybrid NFC cards) should render "We program… Included" plus the description from its option.
