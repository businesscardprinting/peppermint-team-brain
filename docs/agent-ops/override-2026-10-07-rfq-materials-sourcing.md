# Standing override 2026-10-07 (Austin, Cowork, Kismet vending RFQ): **every vendor RFQ asks which paper and foil brands they can buy, and how we get their sample books**

Austin, 7 Oct 2026: "What we're also going to run up against is which factories are using which paper brands and which foil brand colors… whether we can use Hyacinth or whether we can use Chenhui. We need to ask them all those kinds of questions when we send quote requests so that they can tell us whether it's easy for them to order those things or whether they're going to make us use something different. If something different, how do we get the sample books?"

Applies to every vendor quote request from any team or chat: the Ask-vendor / `vendor.request_quote` flow, multi-vendor RFQ rounds and their listeners, Factory Direct outreach and replies, EU-network and nearshore sourcing, and any Cowork chat that emails a vendor. Wins over older RFQ templates until they are rewritten.

## The materials block (add it to every RFQ, ZH + EN for China)
1. **Paper.** "Our specs usually name Hyacinth (悦声 风信子) papers by series, gsm and shade. Can you buy Hyacinth easily? If not, which brands and series do you stock for this kind of job (brand, series name, gsm, caliper, shade)?" For imported stocks (Gmund, Colorplan, Crane Lettra, Stardream, cotton) ask the same: can they buy it, from whom, lead time.
2. **Foil.** "Our specs name Wenzhou Chenhui (温州晨辉) foil by code, e.g. 171M matte gold. Can you buy Chenhui by code (and from which distributor)? If you use another brand, which brand and codes?" Kurz only where PREPRESS-LAW §2 allows it.
3. **Other materials the job depends on:** board/chipboard brand and caliper, Pantone ink system, cotton source, lamination films. Ask only what the spec actually uses.
4. **If they'd substitute:** "Please send your paper sample books and foil swatch card. What do they cost and how would you ship them?" Collect cost and method; the ship-to address is Austin's call per vendor (an Ask with default "hold until he names the address"). Never pay for sample books without Austin's OK (money gate).

## What to do with the answers
- Record them on the vendor's row (Vendor Quote Board `quotes` doc for RFQ rounds; vendor notes in the admin for regular vendors): `materials.paper_brands`, `materials.foil_brands`, `materials.substitutes`, `sample_books` (requested / cost / received).
- A vendor that can't buy Hyacinth or Chenhui is **not disqualified**. Mark it as a materials risk in the comparison and get its sample books (or a first-article photo on the named substitute) before its first client order.
- Customer-facing names stay house names (Hyacinth, Chenhui) as PREPRESS-LAW §2 allows; a vendor's substitute stock is never named to a customer, and its sample book never reaches a customer.

## First applied
Jinlicai, Kismet RFQ PP-K-2026-10, 7 Oct 2026 ~12:00 UTC (Gmail 1a11641fb46e2612): asked for the exact card paper (Hyacinth?), sleeve board, black foil brand/code (Chenhui?), thermography in-house, assembly/packing, digital proof + first-article photo, and paper sample books + foil swatch card (cost, shipping).
