# Print Peppermint — Project Knowledge

## Identity
Specialty print studio. Business cards only. 20 years experience. Finish-first brand (foil, emboss, letterpress, spot UV, thick, metal, plastic, wood). Competing on taste/outcomes/trust, never price/speed. Stack: Lovable + Supabase + Stripe + Resend.

## Design Quality Bar
Approach every decision with the craft of Airbnb (spatial quality), Spotify (typography/info management), Stripe (material precision). This is a premium print studio, not a template. Ship polished, not just functional.

## Design Tokens (use variables, never hardcode)
- **Radii:** 6px badges/tags, 8px buttons/inputs, 12px cards/panels, 16px modals
- **Font:** Inter only. Hierarchy via size/weight/spacing, not color or decoration
- **Colors:** #1A1A1A primary text, #666 secondary, #999 tertiary, #E5E7EB borders, #F9FAFB subtle bg, #E8524A coral accent (sparingly)
- **Buttons:** Primary=dark fill+white text, Secondary=outlined, Tertiary=ghost/text
- **Shadows:** Cards: `0 1px 3px rgba(0,0,0,0.08)`. Modals: `0 8px 32px rgba(0,0,0,0.12)`. Cool-toned only.
- **Transitions:** 0.2s hover, 0.3s expand/collapse, 0.5s page transitions
- **Spacing scale:** 8, 12, 16, 24, 32, 48, 64, 80px. Consistent rhythm across all pages.
- **Mode:** Light only. No dark mode.

## Design Principles
1. **Restraint over decoration.** White space is a feature. When in doubt, remove.
2. **Typography does the heavy lifting.** Hierarchy from size/weight/spacing, not color/borders/fills.
3. **Spatial consistency is non-negotiable.** Inconsistent spacing is the #1 tell of AI-built sites.
4. **Interactions feel physical.** Smooth 0.2s transitions, subtle hover states. Never jarring.
5. **Progressive disclosure.** Show essentials first, let users drill deeper. Don't dumb down.
6. **One dominant element per viewport.** One hero, one primary CTA. If two things compete, one yields.

## Anti-Patterns
- Never use default browser form styling
- Never hardcode colors, spacing, prices, or borders in components
- Never use more than one primary CTA per viewport
- Never use colored alert banners for non-error states
- Never crowd content — when in doubt, add more padding
- Never use decorative borders where spacing alone creates separation
- Never use placeholder/stock imagery — use clean gray placeholder if no real image

## Architecture Rules
1. **Shared components over inline.** If two pages need the same thing, it's a component in `src/components/shared/`.
2. **Data over code.** Prices, options, and copy are data files in `src/data/products/`, not JSX.
3. **Progressive migration.** Every time you touch a file, bring it into compliance. Never break working features to refactor.
4. **Tokens over hardcoded values.** All colors, spacing, radii, shadows defined in `src/lib/tokens.ts`.

## Shared Components (use these, never rebuild inline)
`ConfigSelector` (card/chip/swatch fields), `AddOnToggle` (enhancement toggles), `QuantityPricingTable` (dynamic pricing), `AddToCartBlock` (button+badges), `ProductHeroPrice` (from $X for Y), `AccordionSection` (expandable content), `CrossSellGrid` (related products), `TierBadge` (QUICK SHIP/STUDIO), `ProductCard` (hub cards), `ProductPageLayout`, `HubPageLayout`

## Selection States (global, no exceptions)
- Unselected: 1px border gray-200, white bg
- Hover: border gray-400, bg gray-50
- Selected: 2px border black, white bg (NOT solid fill)
- Disabled: 1px border gray-100, bg gray-50, opacity-60

## Product Page Section Order
Breadcrumbs → 50/50 layout (gallery left, config right) → Config order: Size → Paper → Core → Aesthetic → Enhancements → Quantity Table → Add to Cart + trust badges → Accordions → Learn More callout → Cross-sell → Explore finishes → Custom Quote CTA → Footer

## Trust Badges
Quick Ship: `✓ Free design proof · ✓ 4 business days · ✓ Free shipping`
Studio: `✓ Free digital proof · ✓ 3 week turnaround · ✓ Free shipping`

## Pricing Table Spec
Columns: QTY | PER CARD ($X.XX) | TOTAL (bold) | SAVINGS (% off vs lowest tier, green)
Second tier = "Recommended" badge. Selected row = coral/salmon highlight. Recalculates live on config change.

## File Structure
```
src/components/shared/   ← reusable components
src/data/products/       ← product config + pricing data
src/lib/pricing.ts       ← pricing engine
src/lib/tokens.ts        ← design tokens
src/pages/               ← route-level pages
```

## Maintenance Rule
When changing product features, pricing, or customer/admin UI, also update training docs and the team training section of the site.
