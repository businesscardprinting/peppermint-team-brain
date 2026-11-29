# Override 24 Nov 2026 (Austin, chat, after the QR-2026-1923 Hortense Atelier call): EU prices show VAT already inside, plus the shipping line

Austin: "You need to always make sure with Germans and Europeans that you include the 19% already inside, and remind them that the price includes ground shipping within the European Union, at least within Germany for this order."

## Rule
1. **German and EU consumer quotes show the final gross price, with 19% VAT inside.** Every price line reads as the number they pay ("Endpreise inkl. 19 % MwSt." / "final prices incl. 19% VAT"). Store net in the DB tiers (`vat_enabled`, 19%) so checkout equals the shown gross, and pick nets so the gross is a whole marketing number (policy `claude/policies/currency-prices-whole-numbers.md`).
   - This tightens the 18 Oct rule ("net and incl. 19 %"): lead with gross. A net figure is optional, for businesses that ask.
   - Exception unchanged: another EU country's business with a VIES-valid VAT ID gets 0% (Art. 138).
2. **Every EU quote says shipping is included:** "Versand innerhalb Deutschlands inklusive" for German addresses, "ground shipping within the EU included" for other EU addresses.
3. **First-order discount:** when Austin approves 10% for a new EU customer, bake it into the tier amounts and say so ("bereits mit 10 % Neukundenrabatt"). Margin is checked after the discount, at ≥2.5× net.
4. Mention our in-house designers can rearrange or adapt the customer's file, included in the price.

First applied: QR-2026-1923, resend 24 Nov 12:44 UTC (msg 27c4a783).

Board run: fold one dated line into the top of `standing-overrides.md`.
