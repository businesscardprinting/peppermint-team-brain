# Override 2026-10-29 (Austin): we pre-program NFC chips, included · and every NFC job records who programs what

Fold into `standing-overrides.md` on the next board run.

Austin, 29 Oct (Bobbie QR-2026-1654): "On the 20 cards, we're going to preprogram them. They're not going to do it themselves, so make sure that's included in the specs list and the invoice, and reflected in the price… It doesn't really cost us anything in China."
Later the same day: "For NFC projects, [list] whether we're doing the programming or the customer is doing it. If we already know what's going to be programmed, there should be a description… documented on the order… so we know it now, the customer knows it, and we know it in the future when they place a reorder."

1. **Default for NFC quotes (cards, keychains, tags):** we write each chip with the customer's link (one link, or one per piece from their list), lock it and tap-test it before shipping. Name it in the specs and under "Included", so checkout and the invoice carry it. No separate charge.
2. **Don't offer blank or self-programmed chips as the plan.** If a customer asks, explain how self-programming works, but still recommend that we program them.
3. **URLs not ready?** Ask for links on the customer's own domain (e.g. brand.com/card/01…). We encode and lock those now, and their web team points each one wherever it needs to go later.
4. **Record it on every NFC option and order:**
   - who programs (we / customer / none);
   - content (one link / unique list / vCard / tbd);
   - a short plain description (e.g. "20 links on hibobbie.com/green/01–20");
   - the URL list file;
   - lock and tap test;
   - the chip;
   - status: awaiting links → received → programmed → verified.
   Until NFC-SPEC-1 is published, put it in the option's `nfc` object (`quote.set_options` passes it through) **and** in the "NFC" spec line, and repeat it in the vendor spec text. Reorders start from the same block.
5. **Vendor RFQs:** ask for the encoded + locked + 100% tested price and for a UID-to-URL list.
6. **Pricing:** encoding goes into landed cost at the cost-book rate (5¢/card unless a vendor says otherwise), never as a customer line. Research and the vendor questionnaire are in `claude/pricing/nfc-encoding-pricing.md`.
