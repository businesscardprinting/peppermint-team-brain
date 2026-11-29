# HOLIDAY-1 · Holiday & closure calendar baked into the Ops Grid (Lovable prompt, send in the 17 Nov 06:00–12:00 UTC window, after GRID-2/2b/2c)

Austin, 16 Nov: "Bake in a system that checks the annual calendars each year (US, Chinese and European holidays) and anything that might affect DHL transit time. Maybe we need to tell the factory to finish one day early so it's done before the Chinese New Year break."

BUILD, no publish, $0 AI, $0 API (free public-holiday source). Build on GRID-2's `ops_holidays`.

## Part 1 · Calendar data
- **Extend `ops_holidays`** (additive): `country` (ISO-2), `region`, `kind` (public_holiday / factory_closure / carrier_slowdown / peppermint_closure), `vendor_company_id` (null = everyone in that country), `source` (nager / manual), `starts_on`, `ends_on`, `label` per locale, `impact` (no_production / no_pickup / slow_transit).
- **Countries:** US (Handy, US trade printers, US customers), CN (Hank, Vigor, CLF), RO (Luxury Cards), DE (Austin, Berlin dispatch), PH (Francis), PT (Bailey), BR (Tom).
- **Yearly import:** a server-side cron on 1 Dec, plus monthly refresh. It loads next year's public holidays from Nager.Date (`https://date.nager.at/api/v3/PublicHolidays/{year}/{country}`, free, no key) into `ops_holidays` with `source='nager'`. Dedupe on (country, date, kind).
- **Factory closures (manual, staff-editable):** CNY needs a factory window, not just the 7 official days.
  - **Default:** Hank / CN vendors closed from 10 days before CNY to 10 days after. CNY 2027 falls on Sat 6 Feb, so the default window is 27 Jan → 16 Feb 2027.
  - Staff confirm each vendor's real dates; there's a "Confirm dates with <vendor>" Today item every November.
  - Also Golden Week (1–7 Oct) for CN.
- **Carrier slowdowns (manual seed):** US Thanksgiving week, 15 Dec → 5 Jan peak season (DHL Express), CNY ±2 weeks for China exports.

## Part 2 · Planning math
- Business-day helpers take the vendor's country, Handy's (US) closures and the transit lane: China → US by DHL Express, about 3–5 business days.
- **Ship-out-by and vendor finish targets skip closures.** When a job's path crosses a closure, the vendor's "finish by" date moves earlier, and the row shows:
  > "Finish by Mon 25 Jan (CNY break starts 27 Jan)"
- **Early warnings:**
  - amber 21 days before a closure for every open job whose finish date lands within 5 business days of it;
  - red 7 days before.
- **Owners:** the vendor for finish dates; Peppermint for customer promise dates (a Today item).
- **Quotes tab (GRID-3):** reply-by and lead-time math skip closures too.

## Part 3 · Banners
- Each viewer sees banners for closures that affect them, in their language, starting 10 days before:
  - Hank sees CNY;
  - Handy sees Thanksgiving;
  - staff see all of them.
- **Thanksgiving 2026 banner:** shows from Thu 19 Nov.
  > "US holiday: Thanksgiving Thu 26 Nov (Handy and US printers closed; Fri 27 Nov to be confirmed). Last inbound to Handy for pre-holiday dispatch: Tue 24 Nov. DHL US runs slower that week."
  - The Friday wording stays until Suzanne confirms; then staff edit the row.
- **Staff "Calendar" panel:** the next 90 days of closures by country and vendor, editable.

## Part 4 · Customer side (later, NOT in this job)
- A note for the Quote/Orders autopilots: when a promised date crosses a closure, say so in the quote ("production pauses for Chinese New Year 27 Jan–16 Feb").
- Customer-facing copy never names the vendor or the country of production (firewall). Say "our production partners' holiday break".

## Tests
- Import idempotent.
- Finish-by moves earlier across CNY.
- Banners per role.
- No AI or paid API calls.
- `bun run build` + schema-drift check green.

## Do NOT
- Publish.
- Change pricing or checkout.
- Email vendors.
