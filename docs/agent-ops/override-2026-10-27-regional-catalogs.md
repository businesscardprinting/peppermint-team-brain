# Override 2026-10-27 · Regional catalogs: EU / US / Canada (Austin, Cowork "Print.com API / EU catalog" chat)

Fold into `claude/agent-ops/standing-overrides.md` at the next board run. Applies to the vendor-API lanes (4over, Print.com, SinaLite), the storefront and nav, the i18n/currency lane and Quick Ship pricing.

## Austin's rule (27 Oct)
1. **Europe:** a visitor in the EU sees Print.com's standard products (product mix and specs) mixed with our custom products made in Asia and elsewhere. Default currency is **EUR** when the visitor is in an EU country.
2. **North America (US):** visitors see the 4over trade products and Quick Ship (already built). Default currency is **USD**.
3. **Canada:** visitors see a Canadian standard line via **SinaLite** (production in Ontario), to avoid import tax and cut shipping cost and transit time. Default currency is **CAD**, shown clearly, because Canadians get scared by USD prices.
4. EU and NA catalogs must not get mixed up for the wrong traffic.
5. Visitors can always change language and currency themselves (already built). Never force a language.

## How we implement it (Claude's design, 27 Oct; changes through tests, not opinion)
- **Market** (`us` / `ca` / `eu` / `row`) is separate from language and currency.
  - Source: the visitor's chosen ship-to country, else CF-IPCountry.
  - EU market = Print.com's ship list (EU-27 + GB, CH, MC). Switzerland is quote-only or carries a surcharge.
  - A "Shipping to" choice in the globe menu sets it.
- **One URL per product** (keeps SEO and the one-page-two-paths rule).
  - The buy box shows the visitor's market offer.
  - If the product isn't self-serve in that market, the page stays and the buy box becomes "Made to order for your region" with a prefilled custom quote.
  - Same HTML for crawlers: no cloaking, no region-only URLs.
- **Offers:**
  - One offer per product per market: vendor route, status, currency, native whole-number ladder.
  - The price book gets a market key.
  - The vendor is stamped on the order line; reorders keep it.
- **Nav, Quick Ship hub, JSON-LD offers and the Merchant feed** follow the market.
- **Canada needs its own shipping zone** once the SinaLite route exists. Today it is in `row`, with the +$75 surcharge.
- **Firewall unchanged:** customers never see vendor names, production countries or costs. Allowed wording: "made closer to you", "no import duties".
