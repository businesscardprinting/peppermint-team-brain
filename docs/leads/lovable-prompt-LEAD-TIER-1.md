# LEAD-TIER-1 · Score every new quote lead (A/B/C) so humans and agents work the big ones first

BUILD only. Do not publish. One migration. AI: Anthropic direct with our `ANTHROPIC_API_KEY`, Haiku only. Never the Lovable AI gateway.

## Why
A fast-growing national brand (Bobbie, QR-2026-1654) and Sony Pictures (QR-0807, unquoted since July) sat in the quote list looking like any other request. Austin wants every lead pre-qualified and prioritised by:
- prominence: known brand, fast-growing or well-funded, media or influencer reach;
- size and value of the project;
- long-term potential: repeat, agency, trade.

Human and agent time then goes where the return is highest.

Austin's stance, for the rubric:
- Small and medium up-and-coming brands pay for fancy.
- Big organisations (enterprise, gov, university, hospital) are worth having but have slow, approval-heavy budgets.
- Agencies and print shops mean repeat business.
- Local one-person businesses are normal C leads. They still get great service, just not white-glove time.

## 1. Data (migration)
**`lead_profiles`**
- One row per company key: the business email domain, or a normalised company name for free-mail leads.
- Columns:
  - `key` unique;
  - `company_name`, `domain`, `website`;
  - `summary` (1–2 lines);
  - `industry`;
  - `size_band` (`solo` | `small` | `mid` | `large` | `enterprise` | `public_sector`);
  - `employees_est`, `funding_note`;
  - `signals jsonb` (press, notable investors, social reach, public company, celebrity/media);
  - `score` (0–100), `tier` (`A` | `B` | `C`);
  - `reasons text[]` (max 3 short lines), `sources text[]` (URLs);
  - `model`, `cost_cents`, `enriched_at`.

**`quote_requests`**
- Add `lead_tier`, `lead_score`, `lead_reasons text[]` and `lead_profile_id`.
- Map A to `quote_priority = 'high'`, but only when a human hasn't set priority by hand.

**Settings:** `agent_settings.lead_enrich` jsonb:
```json
{"enabled": true, "daily_cap_cents": 100, "monthly_cap_cents": 2000, "cache_days": 180}
```
Owner-only RLS on `lead_profiles`. Staff see the tier chip and reasons on quotes. Never show any of it to customers.

## 2. Enrichment: one call per new company, then cached
**Trigger:** on insert into `quote_requests` (customer requests, Studio, support conversions; not staff test quotes), queue the row. Then call the edge function `lead-enrich` with pg_net, so no polling cron is needed. As a safety net, a pg_cron job every 30 min re-queues rows that are still unscored after 1 h. It runs SQL only and costs nothing when there's nothing to do.

**Skip without any AI call:**
- free-mail domains (gmail, yahoo, outlook, hotmail, icloud, aol, live, msn, me.com, proton, gmx, web.de, comcast, …) with no company name;
- test, internal and vendor domains (our own, handybindery, alphagraphics, proforma, …);
- a `lead_profiles` row for the key newer than `cache_days`. Copy its tier and reasons onto the quote. Repeat customers cost nothing.

**AI call:**
- Model: `claude-haiku-4-5`, or the cheapest current Haiku.
- Use the Anthropic web search tool, `max_uses: 2`.
- Input: company name, domain, the customer's first name, the request text (≤ 600 chars), and the quoted amount if any.
- Strict JSON output matching the `lead_profiles` columns, at most 400 output tokens.
- Prompt the rubric below. Tell the model to use only what it finds or knows. If it isn't sure, it says so and scores conservatively.

**Rubric** (score 0–100, A ≥ 70, B 45–69, C < 45):

| Signal | Points |
|---|---|
| Known consumer brand, or funded / fast-growing (Series A+, notable investors, big press) | +35 |
| Public company or household-name enterprise | +20 (slow budgets) |
| Media, entertainment, celebrity or influencer reach, or a showcase-worthy brand | +20 |
| Agency, design studio, print shop or reseller (repeat and trade potential) | +15 |
| Government, university or hospital | +10 (keeps B, rarely A) |
| Project value: quoted or likely ≥ $1,500 | +15 |
| Project value: ≥ $5,000 | +25 (instead of the +15) |
| Premium spec words (metal, NFC, foil, letterpress, emboss, rigid box, packaging, edge paint) | +5 |
| Local solo business, no web presence | stays C |

**Caps:**
- Before each call, check the day and month spend against the caps.
- At the cap, stop calling and mark rows `lead_tier = null`, reason "cap reached".
- Post one Needs-you alert per day at most.
- Log every call's cost in the existing AI usage ledger, tagged `lead-enrich`.

## 3. What happens with the tier
- **Internal note** on the quote (internal only, ≤ 2 lines). Example: "⭐ Lead A · Bobbie: national organic infant-formula brand, VC-backed, fast-growing. Showcase + repeat potential." Reasons link the sources.
- **Quotes list:** a tier chip (A in warm gold, B neutral, C none).
  - Filter "A + B only" and sort by tier, then waiting time.
  - Hovering or tapping the chip shows reasons and sources.
- **Quote detail:** a compact company card at the top (name, one-line summary, size, funding, tier, reasons), collapsed by default.
- **Neglect rule.** A daily SQL-only check, no AI. For A/B leads, create one Needs-you item each when:
  - the lead is `new` and unquoted for more than 4 h; or
  - it is `quoted` with no customer reply 5 days after the last send; or
  - it has had 2 automated reminders and no reply.

  Each item reads: first name @ company, what they want, value, and a one-line suggested personal move. After 2 automated reminders, A/B leads leave the automated reminder cadence; the next touch is personal. Nothing else in the follow-up engine changes.
- **Agents:** expose `lead_tier`, `lead_score` and `lead_reasons` in `agent_quote_context`, so the Quote Autopilot, Quote Closer and human-touch cards read them.

## 4. Backfill (owner-only button, not automatic)
- On the admin AI or Quotes settings page: "Score open leads".
- It scores quotes with status `new`, `quoted`, `negotiating` or `proofing`, created in the last 150 days, through the same cache and caps, with a one-time cap of $15.
- Show progress and the final count by tier.

## 5. Guardrails
- Firewall: nothing from `lead_profiles` ever appears in customer emails, portal pages or quote PDFs.
- No scraping of personal social profiles. Company-level information only.
- No change to prices, Stripe, quote sends or customer messaging.

## Tests
- Bobbie (hibobbie.com, metal NFC, $2,295) scores A, with reasons.
- A gmail lead with no company makes no call.
- A second quote from the same domain hits the cache, with no call.
- At the cap: no call and one alert.
- The neglect check creates exactly one Needs-you item per lead, with no repeats.
- The chip, filter and company card render at 1440 px and 390 px.

Report: migration name, function names, an example `lead_profiles` row, the measured average cost per enriched lead from 5 live test leads (use real public brands, not customer rows), screenshots, and test results.
