---
name: "customer-scale-research"
description: "Before pricing or replying to any Print Peppermint quote request, research the customer (email domain, company size, revenue, design sophistication) to set the markup tier, framing, and design-help level."
---

# Customer Scale Research (pre-quote)

Austin always sizes up a customer before he quotes. The point isn't trivia; it's three decisions: **how much markup**, **how to frame the quote** (one-off vs relationship), and **how much design help they'll need**. Run this before the pricing step of any quote, by hand or inside the quote autopilot / watcher tasks. Budget: about 3–5 minutes, a handful of searches. Never log into anything or scrape private data.

## 1. Identify the entity

- Take the domain from the email address. Free-mail domains (gmail, yahoo, icloud, outlook, hotmail, proton, aol) mean "individual or tiny business" unless the request, signature, or name says otherwise; then search the name + company they gave.
- Also use: `company` field, signature block, website links in the request, Studio session notes, consultation booking notes, the call transcript if there was one.
- Check our own history first (admin DB, project `29d6005c-819c-4a6e-8805-422ccd239572`): prior quotes and orders by the same email or domain (`email ilike '%@<domain>'`). Returning customers and colleagues of past customers change everything (63% historical win rate for returning customers).

## 2. How big are they (financial resources)

Search (web search, Firecrawl) for: `<company> revenue employees`, `<company> LinkedIn`, `<company> funding` (startups), `<company> net worth` (individuals / founders / celebrities). Useful sources: the company site (About, locations, "our plants"), LinkedIn company size, Crunchbase, RocketReach/Growjo/ZoomInfo snippets, press, Wikipedia.

Classify:

| Tier | Signals |
|---|---|
| **S — Solo / micro** | free-mail, Etsy/Instagram shop, 1–5 people, new business, "start-up", budget worries in the request |
| **M — Established small business** | real domain, 5–50 staff, local practice, boutique brand, agency |
| **L — Mid-market** | 50–1,000 staff, multiple locations, $10M–$500M revenue, regional brand |
| **XL — Enterprise / big tech / famous** | 1,000+ staff, public or VC-heavy, global brand, household-name founder, high-net-worth individual |

Note whether the buyer is spending company money (procurement, marketing budget) or personal money. Company money on a marketing piece is far less price-sensitive than a founder's own card.

## 3. How design-literate are they (intellectual resources)

Open their website and judge it in 30 seconds:

- **Dated / DIY** (template site, stretched logo, clip-art, no brand system, broken layout): they'll need real design help. Price in a design/file-prep line or a rebuild option, expect more proof rounds, and lead with a render so they see what's possible.
- **Competent** (clean site, consistent logo, decent type): standard file prep; small layout suggestions welcome.
- **Sophisticated** (strong brand system, agency-made, great photography, in-house design team, print/packaging/creative industry): they know what they want. Be technically precise, skip the hand-holding, don't over-explain finishes, and never pad a design fee they don't need.

Also note industry expertise: printers, packaging companies, agencies and designers know production costs roughly. Quote cleanly and credibly; inflated numbers get spotted.

## 4. One-off or long-term?

Look for repeat potential: multiple staff (cards for a team), multiple locations, ongoing collateral (folders, packaging, events, seasonal runs), agencies with many clients, a "pilot" or "first run" in their words, a rebrand in progress. Also referral value: a well-known brand is a case study and a door opener.

## 5. Decide and record

Map the findings to a markup and framing (the house method stays `(production + $30) × markup`, heavy items with freight at cost):

| Situation | Markup | Framing |
|---|---|---|
| Solo/micro, one-off, price-sensitive (and all weddings) | 2.5–3.0× | Lean, show upgrades as +$X, emphasise guidance and care |
| Established small business, one-off | 3.3× (house) | Premium, firm, all-inclusive |
| Luxury / jewelry / high-net-worth individual, taste-driven | 3.3–3.5×+ | Craft and exclusivity; don't discount |
| Mid-market or enterprise with clear repeat potential, or industry-savvy buyer | 2.5–2.8× | Relationship: sharp, credible numbers, speed, "we'll be your specialty partner" |
| XL brand, big tech, VC-flush, marketing budget, low price sensitivity, not industry-savvy | 3.3× | Confident premium, white-glove, render-led; resources are not the constraint, speed and polish are |

Rules of thumb:
- Big + savvy (a printer, a packaging house) → leaner markup, precise specs. Big + not savvy (tech, finance, law) → full house markup is fine; they buy confidence and polish.
- Dated website → add or recommend design help; sophisticated brand → don't.
- Never discount just because they're small; lead lean on build instead (one less finish, a different stock).
- The research never appears in the client message. Never mention their revenue, size or anything found about them. Never say "markup", "margin", "broker".

Write a 3–5 line **Customer read** into the quote's internal notes (or the internal note thread) before pricing:

```
Customer read (<date>): <Company> — <what they do>, <size tier + evidence: employees / revenue / funding / net worth, with source>.
Design: <dated / competent / sophisticated> — <one-line evidence>. Design help: <needed / light / none>.
Relationship: <one-off / repeat potential / strategic> — <why>.
Pricing call: <markup>× · framing: <lean / premium / relationship / white-glove>.
```

## Example (QR-2026-1212, Sep 2026)

Eurostampa North America (jordan.kelley@eurostampa.com) — Cincinnati arm of an Italian family-owned premium wine/spirits label group with six plants; NA ~140–200 staff, $15–34M revenue estimates, group much larger. Design: sophisticated (just rebranded; embellishment experts). Design help: none. Relationship: repeat potential (sales collateral, trade shows). Pricing call: 2.8× · relationship framing, technically sharp — they know what foil and dies cost.