# Vendor RFQ ("Request vendor quote"): status

Owner: Austin. Started 2026-10-03. Prompt: `claude/vendor-rfq/lovable-prompt-VRFQ-1.md`. **Drafted, not sent to Lovable.**

Austin, 2026-10-03: press "request quote from vendor" on every specialty quote as soon as the specs (or close options) are known. In parallel, send the customer a preliminary quote (a bit high is fine). When Hank replies, compare his cost to the preliminary price and adjust, sometimes down to win. He wants it to be one button for humans, plus a backend function for agents.

## How it works today (verified in code and the DB, 2026-10-03)

### Click steps (for a person or a browser agent, right now)
1. Open `/admin/quotes/QR-2026-NNNN`.
2. Scroll to the **Pricing** section. It's visible only to roles that can send quotes, and it's greyed out if the quote is already converted to an order.
3. Under **Quote Options**, in the 2×2 button grid (Add option / preset / Paste JSON / **Ask vendor**), click **Ask vendor** (factory icon).
4. The **"Request Quote from Vendor"** dialog opens. In **Vendor \***, open "Select a vendor..." and pick **Hank Team**. Send stays disabled until a vendor is chosen. The other choices are Vigor Smart Tech, CLF and 4OVER (internal).
5. Review the pre-filled fields. They come from the **customer's original request** (`quote.specs`), **not** the options you priced, so rewrite them from your option:
   - **Product Type** = project type + quote title. **Delete any customer name** (VQR-2026-0010 went out as "From ticket: Contact form: Gabe").
   - Size / Dimensions, Paper / Substrate, Paper Thickness, Print Method (select), Front, Back, Finishes (checkboxes), Finish Details.
   - **Quantity Tiers:** type with **commas**, e.g. `250, 500, 1000`. Spaces alone merge the numbers into one (the `100250500` bug).
6. **Additional Notes for Vendor** is pre-filled with `Customer description:` plus the customer's raw message. **Clear it** and write specs-only notes, because it goes to Hank verbatim.
7. **Include customer's art files** is **ticked by default** when the quote has files. Untick it unless Hank needs the art; it sends the original files and filenames.
8. Click **Send to Vendor**.

### What happens after Send
- A row goes into `vendor_quote_requests` (ref `VQR-2026-NNNN`, status `pending`).
- `notify-vendor-quote` sends a Resend email from `info@mail.printpeppermint.com`, reply-to `info@printpeppermint.com`, to Hank's qq.com address. It lists the specs, quantities and notes, and links to the `/vendor` portal.
- An internal note goes on the quote: "Vendor quote requested from Hank Team — VQR-…".
- **If the email fails, nobody knows:** the error is swallowed and the toast still says sent.

### How the answer comes back
- **Vendor portal** (`/vendor/quotes/<id>`): Hank enters cost per tier (dollars), **one** shipping number, turnaround, dies/setup and notes. That sets status `responded` and rings the staff bell.
- **Email / WhatsApp** (what Hank mostly does now): there is **no admin screen to type the cost in**. VQR-2026-0013's final cost was written with SQL.
- **On the quote:** the answer shows in the **Vendor pricing** section. It's collapsed, visible only to roles that see financials, and appears only once a request exists. It has a markup calculator (×2 to ×4 presets) and **Apply to Quote**, which adds an option named `Hank Team — ×3`. **Rename that option before sending, because the option name is customer-visible.**
- **No price check exists** against `agent_settings.markup_floors`.
- **Agents have no Ops Bus action for vendor requests.** Recent requests (VQR-2026-0013, 0014) were emailed by hand from Gmail and logged with SQL.

### Data facts
- 14 requests since 2026-03: 12 Hank, 1 CLF, 1 Vigor. Status: 8 responded, 5 pending, 1 applied.
- `quote_requests.pricing_source_vqr_id` and `pricing_markup_multiplier` exist, and are set only by Apply to Quote.

## What VRFQ-1 changes
1. **One shared server function** (`src/lib/ops/vendor.server.ts`) behind both the staff button (`/api/admin/ops`) and the Ops Bus. New actions:
   - `vendor.request_quote`: idempotent per quote + vendor + spec hash; writes an internal note; returns the VQR id; dry run shows the vendor email.
   - `vendor.record_cost`: structured per-tier production + freight in cents, for replies that came by email or WhatsApp.
2. **The human screen becomes a button → small sheet → Send:**
   - The vendor defaults to the last used vendor, else Hank.
   - The spec preview is built from the ticked quote options and is editable.
   - Quantity chips, ship-to, one empty notes field, and artwork off by default.
   - A header status chip runs Requested → Vendor replied → Cost entered → Price check.
3. **Vendor firewall, enforced server-side:**
   - Customer name, company, email, domain, phone, URLs, title and description are removed.
   - The send is blocked if anything survives redaction.
   - Artwork is renamed and stripped of EXIF.
4. **Price check:**
   - landed = production + freight + other + $30 handling;
   - our price ÷ landed per tier vs the floor for the quote's `pricing_category`;
   - red if too low, amber above 4.0× ("room to sharpen"), plus a suggested price at the 3.0× target;
   - it never auto-changes a price.
   - The recorded cost also feeds the Ops policy floor check when an agent command carries no `cost_basis_cents`.
5. **Fixes:**
   - customer description no longer pre-fills the vendor notes;
   - the title no longer goes into Product Type;
   - art is opt-in;
   - tiers parse with spaces;
   - email failures are visible with a Retry;
   - Apply to Quote names new options "Option C" instead of the vendor's name;
   - the portal gets per-tier freight.
6. **Optional auto-request setting** (`vendor_rfq_auto`: off / on claim / on first pricing). It ships **off**.

## Log
- 2026-10-03: current feature mapped (code + DB, read-only). VRFQ-1 drafted. Not sent to Lovable; waiting for Austin's go.

## After VRFQ-1 lands (to do)
- Quote Autopilot playbook: once options exist, insert `vendor.request_quote` (default Hank) in parallel with the preliminary quote. When Hank replies, run `vendor.record_cost` and act on the price check through `quote.set_options` / `quote.resend`, within the floors.
- Update the browser-agent click steps above to: Request vendor quote → Send.
