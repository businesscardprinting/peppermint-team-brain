# Override 2026-10-29 ~17:45 UTC (Austin, Cowork): four fixes for the Fri 30 Oct morning window

Austin, on Lovable's two monitoring findings (\"Ask vendor\" RFQs fail to save; VAT customers can't pay): "They also need to be diagnosed and fixed. They don't need to be fixed right this second. They should be scheduled for our morning dev tomorrow when the traffic is low on the site."
Then, same chat: "Another small patch for tomorrow: the new CTA buttons we designed in dark mode… Can you please diagnose and fix this tomorrow morning?"
Then (~18:10 UTC): "Another small patch for tomorrow morning's dev run. I don't know why this button is spilling onto two lines here or why that right arrow chevron is there. I'm not sure if it's still needed in our redesigned CTAs, but please fix this button since it's viewed from every single page on the site."

1. **This is Austin's go for VENDOR-ROSTER-1b** (the live migration that was held this morning for his word): apply the parked `vendor-roster-1.sql` inside the 30 Oct 06:00–12:00 UTC window. Nothing outside the window.
2. Queue for 30 Oct, in this order, one job per prompt, all BUILD only, no publish (timer `trig_01Dbfp2cfoRyTJU4FmjayCwQ`, 06:17 UTC):
   a. VENDOR-ROSTER-1b: `claude/vendor-rfq/vendor-roster/lovable-prompt-VENDOR-ROSTER-1b.md`
   b. VAT-STRIPE-1: `claude/finance/vat/lovable-prompt-VAT-STRIPE-1.md`
   c. CTA-DARK-1: `claude/storefront/cta-system/lovable-prompt-CTA-DARK-1.md`
   d. CTA-FOOTER-1: `claude/storefront/cta-system/lovable-prompt-CTA-FOOTER-1.md` (footer "Open the Studio" wraps onto two lines because of a leftover arrow SVG)
3. The Stripe key permission (Tax Rates: Write, Invoices: Read) is Austin's own step (Stripe = Austin-only). Agents never edit Stripe keys.
4. Standing lesson: a Lovable "issues found" or monitoring finding that isn't a live customer dead end goes on the next morning-window timer, not straight to Lovable and not to the "Try to fix" button (see `override-2026-10-21-no-dev-in-peak-hours.md` item 4).
5. **Standing rule (CTA system, answers Austin's "is the arrow still needed?"): No.** `BuyButton` / `GoButton` / `AiButton` children are text only. The component draws its own icons: `ai` = sparkle + ring (never an arrow), `go` = arrow chip, `buy` = price + arrow. No SVGs, icon components or `→` glyphs inside a primary-action label. CTA-FOOTER-1 adds a build-time guard test for this.
