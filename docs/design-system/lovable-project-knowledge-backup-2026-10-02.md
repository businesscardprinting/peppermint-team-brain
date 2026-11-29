# Print Peppermint — Project Knowledge

## Identity
Specialty print studio. MULTI-PRODUCT: business cards + wedding invitations are live; stickers, letterhead, envelopes, notecards, hang tags, boxes are rolling out. 20 years experience. Finish-first brand (foil, emboss, letterpress, spot UV, thick, metal, plastic, wood). Competing on taste/outcomes/trust, never price/speed. Stack: Lovable + Supabase + Stripe + Resend.

## Standing decisions from Austin, 2026-10-01 (override any older queued job spec)
1. **Wedding pages use the house editorial register, NOT "Atelier Light".** In queued wedding jobs (W1–W5 and their "WEDDING ADDENDUM"), ignore everything about ivory/blush/sage tokens, a light register, florals and the `wedl-*` images. Use the existing tokens and the dark editorial `wed-*` photos, except `wed-06`. Voice: cool, clever, unexpected; weddings for designers, architects and print nerds, never generic floral sweetness. Keep the Pinterest extras (tall crops, `data-pin-description`).
2. **Captions:** product photos get no "Illustration" or "AI" caption. Invented projects are labelled "Design exploration" and are never presented as client work. Everything pictured must be makeable.
3. **Reprint promise:** "If you're not happy, we reprint."
4. **Shipping:** "Free shipping within the continental US".
5. **Standard (formerly Quick Ship):** "ships in 3–4 business days after proof approval". This is an estimate; never guarantee an in-hand date.
6. **Combos:** edge foil + rounded corners is allowed (remove any block). Spot UV on cotton is allowed: never say it can't be done, and never mention thermography on the front end.
7. **Dark or black stock edges are foil-stamped only.** No painted edges on dark stock.
8. **Letterpress:** 48pt is the standard; 32pt is also orderable.
9. **Mini card:** 3.5 × 1.5 in (1 × 3 in on request).
10. **No invented testimonials or ratings.** Remove "Sarah Chen" and "Marcus Webb". Real reviews come in a separate job.
11. **The founder's own wedding suite case study is public.** Feature it.
12. **Never mention production location, vendors, trade printers or factories** on the front end.
13. **Naming the two ways to buy:**
    - **"Standard"**: ready to order (formerly "Quick Ship");
    - **"Custom"**: made to your spec (formerly "Studio" as a buying path).

    Use these words in new copy, badges and nav. "Studio" stays as the name of the design tool (Gus). Don't rename routes; a separate job does the label sweep.
14. **Inspiration concepts may show the business name and its website domain** (linked out) when the session is public. This overrides the consent-only rule in INSP-0 item 3. Raw brief text (emails, phones, descriptions) is never rendered as text. Personal-name slugs stay noindex until INSP-1.

## Cross-Product Parity (CRITICAL)
When a fix or improvement benefits one product type and its logic applies to others, implement it for ALL product types (business cards, wedding invitations, and future stickers, letterhead, envelopes, notecards, hang tags, boxes).
- Fix it in the SHARED component or edge module so every product inherits it.
- If a per-product fork exists, unify it or apply the change to every fork.
- Every build that touches a product flow states which flows it affects and confirms none are stale.
- The failure mode to avoid: the reference-image upload worked in the card flow but was silently dropped in the wedding flow.

## Design Lenses (scoped by layer, never mix)
- **Bejamas Lens → the APP's UX/UI.** Use A = Dark Editorial Luxe (hero) and C = Warm Editorial (content/trust); NEVER B = Bright Playful on money surfaces. One coral accent on disciplined neutrals, type and material as the hero, generous negative space, serif × sans tension, letterspaced caps labels.
- **Per-product design lenses → the AI's generated OUTPUT** (e.g. WEDDING-DESIGN-RULES). Cite the governing lens in relevant builds.

## Design Quality Bar
Approach every decision with the craft of Airbnb (spatial quality), Spotify (typography/information management) and Stripe (material precision). Premium print studio, not a template. Ship polished.

## Design Tokens (use variables, never hardcode)
- **Radii:** 6px badges/tags, 8px buttons/inputs, 12px cards/panels, 16px modals
- **Font:** Inter only. Hierarchy via size/weight/spacing, not color or decoration
- **Colors:** #1A1A1A primary text, #666 secondary, #999 tertiary, #E5E7EB borders, #F9FAFB subtle bg, #E8524A coral accent (sparingly)
- **Buttons:** Primary = dark fill + white text, Secondary = outlined, Tertiary = ghost/text
- **Shadows:** Cards `0 1px 3px rgba(0,0,0,0.08)`, Modals `0 8px 32px rgba(0,0,0,0.12)`. Cool-toned only.
- **Transitions:** 0.2s hover, 0.3s expand/collapse, 0.5s page transitions
- **Spacing scale:** 8, 12, 16, 24, 32, 48, 64, 80px.
- **Mode:** Light only. No dark mode.

## Design Principles
1. Restraint over decoration. White space is a feature.
2. Typography does the heavy lifting.
3. Spatial consistency is non-negotiable.
4. Interactions feel physical (0.2s, subtle hovers).
5. Progressive disclosure.
6. One dominant element per viewport: one hero, one primary CTA.

## Anti-Patterns
- No default browser form styling
- No hardcoded colors, spacing, prices or borders in components
- No more than one primary CTA per viewport
- No colored alert banners for non-error states
- No crowding; no decorative borders where spacing separates
- No placeholder/stock imagery (use a clean gray placeholder)
- **Never render concept "tier" badges** (BEST MATCH / ELEVATED / BOLD / QUICK SHIP / STUDIO, etc.) on generated concept cards.
- **Never flag a single concept as "needs production review".** Every project gets full review. Show one universal reassurance line on all concepts; feasibility notes stay admin-only (`internal_production_note`).

## Architecture Rules
1. Shared components over inline (`src/components/shared/`).
2. Data over code: prices, options and copy live in `src/data/products/`.
3. Progressive migration: bring touched files into compliance and never break working features.
4. Tokens over hardcoded values (`src/lib/tokens.ts`).
5. Parity-first (see above).

## Shared Components (use these, never rebuild inline)
`ConfigSelector`, `AddOnToggle`, `QuantityPricingTable`, `AddToCartBlock`, `ProductHeroPrice`, `AccordionSection`, `CrossSellGrid`, `ProductCard`, `ProductPageLayout`, `HubPageLayout`

## Selection States (global)
- Unselected: 1px gray-200 border, white background
- Hover: gray-400 border, gray-50 background
- Selected: 2px black border, white background (NOT a solid fill)
- Disabled: 1px gray-100 border, gray-50 background, opacity-60

## Product Page Section Order
Breadcrumbs → 50/50 layout (gallery left, config right) → Config: Size → Paper → Core → Aesthetic → Enhancements → Quantity Table → Add to Cart + trust badges → Accordions → Learn More → Cross-sell → Explore finishes → Custom Quote CTA → Footer

## Trust Badges
- **Standard:** `✓ Free design proof · ✓ Ships in 3–4 business days · ✓ Free shipping (continental US)`
- **Custom:** `✓ Free digital proof · ✓ 3 week turnaround · ✓ Free shipping (continental US)`

## Pricing Table Spec
- **Columns:** QTY | PER CARD ($X.XX) | TOTAL (bold) | SAVINGS (% off vs the lowest tier, green).
- **Second tier** gets a "Recommended" badge.
- **Selected row** is highlighted in coral/salmon.
- The table recalculates live whenever the configuration changes.

## File Structure
`src/components/shared/` reusable components · `src/data/products/` product config and pricing data · `src/lib/pricing.ts` pricing engine · `src/lib/tokens.ts` design tokens · `src/pages/` route-level pages

## Maintenance Rule
When changing product features, pricing, or customer/admin UI, also update the training docs and the team training section of the site.

## Typography Rule (always)
- Every multi-line heading uses `text-wrap: balance`, inherited from the global rule in index.css. Never remove it.
- Body text uses `text-wrap: pretty`.
- No single-word orphan lines in headings. Glue short accent phrases with `&nbsp;`.
- Never fix line breaks with `<br>` or width hacks.
