# EU VAT findings for checkout (research, 5 Oct 2026) — facts, not tax advice; ⚠ = Steuerberater

**Bottom line:** VAT depends on where the goods **ship from** (§3 Abs. 6 UStG), not only where the customer is. Print Peppermint is a German-established seller (run from Berlin by a German resident, German USt-IdNr).

| Ships from → to | Treatment | Invoice note | Import VAT paid by |
|---|---|---|---|
| DE/Berlin → DE (B2B/B2C) | 19% | full §14 invoice | — |
| DE/Berlin → EU business, VIES-valid VAT ID | 0% intra-Community supply (§4 Nr.1b, §6a; Art.138); ZM filing; proof of arrival | „Steuerfreie innergemeinschaftliche Lieferung (§ 4 Nr. 1b, § 6a UStG / Art. 138 MwStSystRL)“ + both VAT IDs | — |
| DE/Berlin → EU business without VAT ID | 19% | — | — |
| DE/Berlin → EU consumer | 19% while EU-wide cross-border B2C ≤ €10k (prior + current year); above → destination rate via OSS (§3c, §18j) | — | — |
| DE/Berlin → UK/CH/US/CA | 0% export (§4 Nr.1a, §6) | „Steuerfreie Ausfuhrlieferung“ | customer |
| China/US → DE customer, DAP | not taxable in Germany | „Nicht im Inland steuerbar (Lieferort Drittland, § 3 Abs. 6 UStG). Einfuhrabgaben trägt der Empfänger.“ | customer (19% EUSt + duty + carrier fee) |
| China/US → DE customer, DDP (we import) | 19% (§3 Abs. 8); we deduct EUSt | §14 | us |
| China/US → EU business | not taxable in DE; **Art. 138 does not apply** | as DAP | customer |
| China/US → EU consumer ≤ €150 | IOSS → destination VAT at checkout; without IOSS → no VAT from us | — | customer (+ €3/tariff line duty from 1 Jul 2026, Reg. (EU) 2026/382) |
| China/US → EU consumer > €150 | not taxable in DE (DAP); DDP into another EU state needs registration there ⚠ | as DAP | customer |

- Rate: business cards, stationery, invitations, packaging, metal cards = **19%** (7% only for books/newspapers etc., Anlage 2 Nr. 49).
- €10k threshold applies only to goods dispatched from inside the EU.
- Charging 19% on a China-shipped EU order = customer taxed twice + we still owe the shown VAT (§14c ⚠). The playbook rule "EU quotes in EUR with 19% VAT" and the "Art. 138" wording on China-origin B2B quotes are wrong for China/US-shipped goods.
- German trade printer drop-shipping to another EU country = chain transaction (§3 Abs. 6a) ⚠.
- Consumer prices must be shown incl. VAT (PAngV §3) and extra costs disclosed (§6), e.g. import VAT/duty on non-EU-origin goods.
- UK: B2C ≤ £135 needs UK VAT registration (even shipped from DE). CH: 8.1%; small consignments ≤ CHF 5 tax exempt.

**Current site (audit):** quote VAT = manual 19% flag added as a product line (`quote-pay`, `create-checkout-session`), decided before destination is known; cart charges no VAT; no VIES/VAT-ID logic; webhook records VAT wrongly (~line 1585); zone surcharge untaxed; invoice PDF reads non-existent `order.shipping_cost`, hides VAT when `vat_amount` empty, hard-codes "Flower Mound, TX, USA", no USt-IdNr / Leistungsdatum; Stripe also issues a duplicate invoice. Orders to review: PP-2026-0419 (SE, €979.37 incl. VAT, not recorded), PP-2026-0158 (IT), PP-2026-0212 (US quote with 19% VAT).
**Stripe Tax:** can't take a ship-from address in Checkout (assumes head office Berlin) → would wrongly tax China-origin orders. Live account: tax settings pending, no registrations. Chosen: own rule table + Stripe TaxRates (VAT-1, sent 5 Oct plan mode); Stripe Tax later only for DE/EU-origin orders if OSS arrives.

**For the Steuerberater:** sole proprietor vs partnership; ZM/OSS/IOSS setup; chain transactions with German printers; Berlin re-ships (goods at rest vs §3c Abs. 2); correcting past invoices that showed 19% or Art. 138 on China-origin orders; EU B2C volume vs €10k; UK ≤ £135; duty on B2B imports (ch. 49/48/39/73); e-invoicing mandate timing; UStVA reporting of non-taxable foreign supplies.

Sources: gesetze-im-internet.de UStG §3, §3c, §6a, §14a, §18k, Anlage 2; PAngV §3, §6; taxation-customs.ec.europa.eu (€3 duty); gov.uk overseas goods; estv.admin.ch; docs.stripe.com tax pages (registering, EU, ship-from-address, checkout tax IDs, tax behavior, tax codes, adaptive pricing).
