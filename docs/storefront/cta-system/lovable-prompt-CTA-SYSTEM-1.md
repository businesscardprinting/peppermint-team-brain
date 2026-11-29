# CTA-SYSTEM-1 · Storefront primary buttons: one system, three jobs (buy / go / AI)

Written 24 Oct 2026 by Cowork (Austin chat: "primary CTA exploration", canvas https://claude.ai/artifact/FVAP6diUskDxFGxoAmtzux). Austin picked the direction; the details below are Claude's calls under his "I'll let you make the rest of the decisions". Sent Sat 24 Oct ~15:05 UTC on Austin's explicit one-time weekend override of the 06:00–12:00 UTC window ("You can send now since it's a weekend… temporarily, not permanently"). CHAT-DOCK-1 is not sent yet and follows on Sun 25 Oct 06:03 UTC.

---

CTA-SYSTEM-1. BUILD only, no publish. Front end only: no migration, no edge function, no AI, no cron. Storefront and customer portal only; **do not touch `/admin`, `/desk-preview` or `/team` UI.** Don't undo ADMIN-NAV-3, MOBILE-3, QS-POLISH-1 or any other earlier work. Austin approved running this now (Saturday, low traffic, front end only), so no need to wait for a morning window.

**Order note:** a separate job, CHAT-DOCK-1, comes *after* this one. It will add a shared `MobileBottomBar` and dock the chat launcher into phone sticky bars. So in this job: **don't create `MobileBottomBar` and don't move or hide the chat launcher.** Restyle the buttons inside the existing sticky bars in place, using the new `BuyButton` / `AiButton` components, so that CHAT-DOCK-1 can drop those same components into its bar later. Leave the chat launcher's current behaviour exactly as it is today.

## Why
Today the primary button is one coral slab with the price jammed into the label ("Add to Cart — $290"), title case, flat hover. It reads like a generic e-commerce theme. Austin approved a small, deliberate system where each button shape means one job, and customers learn it:

| Job | Variant | Look | Where |
|---|---|---|---|
| Buy (money moves) | `buy` | **Split ledger**: warm coral label segment + ink price segment on the right, mono price, coral arrow | Add to cart, Pay, Approve and pay, Checkout. One per viewport. |
| Go somewhere | `go` | **Arrow chip pill**: ink pill, coral round chip at the right end with an arrow | Get a custom quote, Get a price, Book a call, hero/landing CTAs, "Order the sample pack" when it's the page's main action |
| AI action | `ai` | **Agent ring**: ink fill, thin animated coral→peach→lilac border, small spark icon | Studio and AI art director actions: "Design this in the Studio", "Start in the Studio", "Try the Studio", "Check my artwork" |

Everything else keeps the existing `default` / `outline` / `ghost` variants. Coral fill is reserved for `buy`. Nothing else on the storefront gets a coral-filled button.

## 1. Warm the brand coral (one token, both modes)
In `src/styles.css`, change `--brand-coral` from `354 100% 65%` (#FF4F5E) to **`4 100% 65%`** (#FF584D) in the light theme (line ~789) and the dark block (line ~961), and update the comments that cite #FF4F5E. It's warmer and more truly coral, and moves away from error red. Don't change `--brand-coral-ink`, `-tint` or `-small` unless a contrast check now fails. Report any that do.
- **Do not change the logo.** `PeppermintWordmarkNew.tsx` keeps its own `#FF4F5E`. The logo colour is Austin's call and isn't part of this job.
- Label on coral stays near-black (`--on-coral`), never white. Ink on #FF584D ≈ 6:1.

## 2. One component: extend `Button` (src/components/ui/button.tsx)
Add the three variants to `buttonVariants`, plus a small wrapper for the two-part layouts. Suggested: `src/components/ui/primary-action.tsx` exporting `BuyButton`, `GoButton`, `AiButton`, all built on `Button`/`Slot` so `asChild` + `<Link>` keep working. Keep `variant="cta"` as a deprecated alias that renders `buy` without a price segment, so nothing breaks. Then migrate the call sites below.

Shared rules for all three:
- Height **52 px** desktop/tablet, **48 px** phones (<768) and inside sticky bars. Full width in config columns and cards; auto width (min 200 px) in heroes.
- Label: `font-ui`, 15 px, weight 600 (`buy`) / 500 (`go`, `ai`), sentence case ("Add to cart", never "Add to Cart" or uppercase). `whitespace-nowrap`; the label may ellipsis, **the price never truncates**.
- Radius: `buy` and `ai` 12 px (concentric inside the 16 px price card). `go` is a full pill (999 px).
- Motion: 160–480 ms, `cubic-bezier(.2,.7,.2,1)`. All hover effects sit under `@media (hover: hover) and (pointer: fine)` so phones and tablets never get sticky hover states. Every device gets the press state (`:active` → `translateY(1px)`, 90 ms).
- `@media (prefers-reduced-motion: reduce)`: no transforms, no ring animation, no chip expansion; colour changes only.
- Focus: `:focus-visible` 2 px ring in ink, 3 px offset (coral ring on dark surfaces). Never remove the outline without replacing it.
- Disabled: 50% opacity, no hover, no animation, `aria-disabled`.
- Loading (when the caller passes `loading`): lock the current width (no layout shift), swap the content for three 6 px dots pulsing in `currentColor`, `aria-busy="true"`, block double clicks. Success (optional `successLabel`, e.g. "Added · 250 cards" with a check icon): show it for 1.8 s, then revert, but only when the action keeps the customer on the page. If it opens the cart drawer or navigates, skip success. **Don't change what add-to-cart actually does.**
- Keep every existing `onClick`, analytics `track(...)` call, `data-*` hook (e.g. `data-ps-hero-cta`) and href exactly as they are.

### `buy`: split ledger
```
[  Add to cart                    | $290 → ]
   coral #FF584D, ink label 600     ink #141413 segment, cream mono price, coral arrow
```
- Container `overflow:hidden`, coral background, `justify-content: space-between`, padding-left 20 px.
- Right segment: stretches full height, ink background, `font-mono` 14 px tabular price in the cream foreground, 16 px stroke arrow in brand coral, gap 10 px, padding 0 18 px. Hairline-free (the colour change is the divider).
- No price passed → no segment; the arrow sits at the right end of the coral (padding 0 20 px).
- Hover (fine pointer): coral lightens to `hsl(4 100% 69%)`, arrow nudges `translateX(3px)`.
- Price string: accept "$290", "€240" etc. Normalise legacy labels the way `OrderCTA` already does (strip "Add to cart —").
- On ≤360 px viewports the arrow inside the price segment hides; label and price stay.

### `go`: arrow chip pill
- Ink pill, cream label, padding-left 24 px. A 44 px coral circle sits inside at `right:6px; top:6px; bottom:6px` with a 16 px ink arrow, rotated −45° at rest.
- Hover (fine pointer only): the coral chip widens to `calc(100% - 12px)` over 480 ms, the label turns ink, the arrow rotates to 0°. Chip is `z-index:-1` with `isolation:isolate` on the button so the label stays on top.
- Touch devices: no expansion. Arrow sits at 0°, and `:active` darkens the pill slightly.
- An optional right-side value (e.g. "from $220") sits before the chip in mono with `margin-right: 52px`. Only use it where the page already shows that number.

### `ai`: agent ring
- Ink fill, cream label, 1.5 px border drawn as `linear-gradient(#141413,#141413) padding-box, linear-gradient(90deg, brand-coral, #FFC2A8, #E3D4FF, brand-coral) border-box` with `background-size:100% 100%, 300% 100%`, animating `background-position` 0%→100% over 4 s `ease-in-out infinite alternate`.
- Leading 16 px spark icon (the four-line asterisk-style spark, stroke, peach `#FFB59C`). It rotates 90° on hover. **Use a generic spark, not the Peppermint swirl logo.**
- Hover (fine pointer): soft glow `0 0 0 4px rgba(255,88,77,.12), 0 10px 28px -12px rgba(255,120,100,.7)`.
- At most **one animated `ai` button per viewport**. A second one on screen renders the static ring. Pause the animation when the button is off screen (IntersectionObserver toggles a `data-inview` attribute; CSS runs the animation only when `[data-inview]` is set).
- Not used for checkout or pay, ever.

## 3. Migrate these call sites (storefront + customer portal)
**buy**
- `src/components/shared/BuyNowConfigurator.tsx:396` (this is the Dual Raised / Quick Ship page Austin screenshotted): `label="Add to cart"`, `price={usd(priced.total)}`.
- `src/components/shared/BuyNowFromCard.tsx:42`, `src/components/product/OrderCTA.tsx:34` (label + price into the segment, drop the "·" join).
- Phone sticky bars: `page-system/interactive.tsx` `StickyBuyBar`, `product/MobileStickyCart.tsx` (today it's an uppercase black 2 px-radius button: replace it with `buy` at 48 px), and the product pages' own phone bars. In a sticky bar the button is `flex:1`, keeps `env(safe-area-inset-bottom)` padding and shows the price in the ink segment. Drop the separate price text on the left where it would duplicate the segment, but keep the subtitle (e.g. "250 cards") as a small line if the bar has room. Otherwise put it in the button's `aria-label` ("Add 250 cards to cart, $290").
- Product pages with their own inline "Add to Cart" buttons (grep "Add to Cart"): KraftProduct, SquareBusinessCards, CustomBlackProduct, HolographicBusinessCards, FlatSpotUVProduct, CustomDieCutProduct, CircleOvalBusinessCards, EssentialPlasticProduct, EssentialFlatFoilV2, RecycledProduct, RoundedCornerBusinessCards, ThickUncoated32pt, CustomThickProduct, RaisedFoilSoftTouch, CustomSpotUVProduct, TriplexBlackCore32pt, Samples, classic/SoftTouchClassicProduct, `visualizer/shared/ConceptCardPricing.tsx`.
- Customer portal pay actions: `pages/dashboard/QuoteDetail.tsx` and `components/dashboard/InvoiceView.tsx` (the main "Pay / Approve and pay" button only), and the public quote pay bar (`pages/PublicQuote.tsx`) if it has one.

**go**
- `PresentationFoldersPage.tsx:36` "Get a folder quote", `routes/postcards-flyers/flyers.tsx:39` "Get a flyer quote", `PersonalStationeryPage.tsx` "Get a price" (stays secondary next to the AI button there, see below), plus page-level "Get a custom quote" / "Book a call" buttons that are currently coral or ink fills on landing pages and the SEO pages (`pages/seo/*`). Inline text links stay text links. Don't convert links inside paragraphs.

**ai**
- `ProductDetailPage.tsx:163` "Design this in the Studio", `PersonalStationeryPage.tsx` "Design yours in Studio" (the `go`/outline "Get a price" sits beside it as secondary), the home page Studio CTA in `pages/Index.tsx` (including the phone "Start in the Studio" sticky bar, whose button becomes an `ai` button in place), and the Studio CTAs in `CollectionKit`, `pages/seo/*`, guides and `FlatProductPage` / `PostcardsFlyers` / `DesignServicePage`.
- **Leave the header's "Open Studio" button as it is** (compact top-bar control). Leave the chat launcher, kickers, badges, links and the cookie banner alone.

**Audit**
- Grep storefront files for any other element that is a coral-filled button (`bg-brand-coral` on a `button`/`a`). Migrate it to the right variant or tell me why not. Coral on non-buttons (kickers, dots, the chat launcher, progress) stays.
- Rule: one `buy` per viewport. If a page shows the in-page `buy` and the sticky bar at the same time, the sticky bar stays hidden until the in-page CTA scrolls away (that's the existing behaviour; keep it).

## 4. Preview route (so it can be checked without logging in)
Add `/cta-preview`, preview host only, 404 on the production domain (same guard pattern as `/desk-preview`, excluded from sitemap and SEO). It shows every variant × state (rest, hover forced via a `data-force-hover` attribute, focus, loading, success, disabled, with/without price, long label "Add 1,000 cards to cart", euro price) on light and dark surfaces, plus a phone sticky-bar mock (one bar with `buy`, one with `ai`).

## 5. Guard tests (fail the build)
Playwright at **1440×900, 1024×768, 768×1024, 390×844 and 360×740** on `/business-cards/dual-raised`, one product page using `OrderCTA`, one with `MobileStickyCart`, the home page, `/cta-preview` and a customer quote fixture if one exists:
- primary button height ≥ 48 px; label on one line (`getClientRects().length === 1` on the label span);
- price segment not clipped (`scrollWidth <= clientWidth`), and no horizontal page overflow (`document.documentElement.scrollWidth <= innerWidth`);
- `elementFromPoint` at the button centre hits the button (nothing overlaps it). Known issue, not yours: the floating chat bubble can sit over the right end of phone sticky bars. CHAT-DOCK-1 fixes that next, so don't touch the launcher here; the centre-point check is enough;
- computed label/background contrast ≥ 4.5:1 for `buy`, `go` and `ai` at rest;
- with `prefers-reduced-motion: reduce`, `getAnimations()` on the `ai` button is empty;
- keyboard: Tab reaches the button and the focus ring is visible (outline or box-shadow present).

Unit test: `cta` alias renders `buy`; `buy` without price renders no segment; `loading` sets `aria-busy` and keeps the width.

Add to `AGENTS.md` / `mem://`: **"Storefront buttons: `buy` (coral split ledger) = money moves, one per viewport; `go` (ink arrow-chip pill) = navigate; `ai` (agent ring) = Studio/AI only, never pay. Coral fill is reserved for `buy`. Sentence case labels. Hover only on fine pointers."**

## Report back
Commit hash, credits, files touched, test results. Screenshots of `/cta-preview` at 1440 and 390, and of `/business-cards/dual-raised` at 1440, 768 and 390 (the 390 one scrolled so the sticky bar shows). List every call site migrated and every coral button you left alone, with the reason. One-line rollback.

Run the full build and fix until it passes.
