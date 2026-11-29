# Override 2026-10-24 (Austin, Cowork): storefront primary buttons = buy / go / AI

Source: Austin's chat reviewing the 10-treatment CTA exploration (canvas https://claude.ai/artifact/FVAP6diUskDxFGxoAmtzux).

Austin: "I like the split ledger ones a lot, and it's nice to see the coral, black, and white together. I like the very last one too, the rounded one... I agree with warming up the coral tone. I don't want to go deeper, and I don't like the deeper tone. I like... having different buttons for different functions, like the AI stuff. The foil sheen is kind of okay, but it seems a little common with AI stuff now... I'll let you make the rest of the decisions."

Rules (apply to all storefront and customer-portal UI work and every Lovable prompt that adds a button):
1. **buy** = split ledger (warm coral label segment + ink price segment, mono price, coral arrow). Only for money moves (add to cart, pay, approve and pay). One per viewport.
2. **go** = arrow-chip pill (ink pill, coral chip, arrow). For navigation CTAs: custom quote, book a call, hero and landing actions.
3. **ai** = agent ring (ink fill, animated coral/peach/lilac border, spark icon). For Studio and AI actions only. Never for pay. One animated per viewport.
4. Coral fill is reserved for `buy`. Label on coral is always near-black, never white. No deep red / white-text variant.
5. Brand UI coral warms from #FF4F5E (hsl 354 100% 65%) to #FF584D (hsl 4 100% 65%). The logo swirl colour is NOT changed by this rule (Austin's call, open).
6. No foil-sheen buttons (reads as generic AI-site styling).
7. Sentence case labels ("Add to cart"). Hover effects only on fine pointers; press state everywhere; reduced motion respected.

Build: CTA-SYSTEM-1 (`claude/storefront/cta-system/lovable-prompt-CTA-SYSTEM-1.md`), status `claude/storefront/cta-system/00-status.md`.
