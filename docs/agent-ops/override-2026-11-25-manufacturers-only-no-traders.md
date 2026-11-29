# Override 2026-11-25 · Manufacturers only, no traders

Austin, 25 Nov 2026 (Cowork, Julia Dean coffee gift box RFQ, PP-JKC-2026-11): "Please make sure we're only dealing with manufacturers and not traders."

Applies to: every RFQ round, the Auto-RFQ / Sourcing Desk, Quote Autopilot vendor picks, Estimating, Orders Autopilot vendor awards, and any Cowork chat that contacts or picks vendors.

## The rule
- New vendors must be the **factory that makes the goods**. Trading companies, agents, resellers and US/UK "custom box" storefronts that outsource production are out.
- **Existing exception: Hank** (long-standing broker relationship, Austin's call). Austin can name other exceptions; record them here.
- A factory's own export arm (e.g. a Hong Kong company owned by the same group as the factory) is fine if they show the factory.

## How to check, before a vendor's price is used in a customer quote
1. Ask in the RFQ, or in the first reply (EN + 中文 for China): factory legal name, full factory address, whether the quoting company owns the plant, a short video or photos of the production line, and a business licence (plus ISO/BSCI/FSC if they have them).
2. Red flags: an office address in a CBD tower (e.g. Futian, Shenzhen), a company name from another trade (e.g. "Jewelry Industry Ltd" quoting boxes), "free shipping + free design" storefront language, a US suite address with no plant, a site founded in the last 1–3 years, or quoting every product category.
3. Until the check passes, mark the vendor `manufacturer_status: unverified` in the vendor directory; once it passes, `factory`; a trader gets `trader` and gets no further RFQs. (Add the field to `vendor_directory` on the next vendor-hub Lovable send.)
4. Unverified prices can be used as benchmarks only, never as the basis for an award.

## First application (25 Nov, PP-JKC-2026-11 box round)
- INFFY: claims a Guangdong factory plus an HK trading arm. Asked for factory name, address, video, licence.
- H&B / Hibo (Joey Zhang; inquiry@hibobestgift.com): proforma from "H&B Jewelry Industry Ltd" at a Futian office address. Asked for factory proof.
- Deluxe Boxes: US storefront; a trade directory lists a factory in Punjab, Pakistan. Asked.
- Elite Rigid Boxes: Houston suite address, founded 2022, links to boxagency.co. Likely a broker. Asked, and offered to close out if not a factory.
- Unified Packaging: Denver, CO rigid-box maker (est. ~2004). Asked to confirm in-house production.
