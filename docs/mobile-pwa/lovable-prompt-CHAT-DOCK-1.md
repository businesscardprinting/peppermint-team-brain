# CHAT-DOCK-1 · Storefront phones: chat docks into the sticky bar (one bottom slot)

Sent 24 Oct 2026 by Cowork (Austin chat from his iPhone, screenshot of printpeppermint.com home: the floating chat bubble sits on top of the right end of the "Start in the Studio" sticky bar).

---

BUILD only, no publish. Front end only, no migration, no AI, no cron. Don't touch desktop (≥768 px) except where a shared component needs a phone branch. Don't touch the admin or MOBILE-3 / ADMIN-NAV-3 work.

**Built on top of CTA-SYSTEM-1 (sent 24 Oct ~15:05 UTC, before this job).** The sticky-bar CTAs now use the new `BuyButton` (coral split ledger with an ink price segment) and `AiButton` (agent ring) components at 48 px tall. When you move bars into `MobileBottomBar`, keep those components and their props exactly as they are. Don't swap them back to plain buttons or restyle them. Because the bar CTA is now 48 px, the docked chat button is **48×48** (this overrides the 40 px mentioned below), with the CTA's 12 px radius. The coral split-ledger CTA keeps `flex-1`, and the chat button sits to its right with an 8 px gap.

## The bug (verified in the repo)
On phones the floating chat launcher (`src/components/chat/ChatLauncher.tsx`, `.chat-launcher-dock` in `src/styles.css`, fixed bottom-right, 52 px, z-45) overlaps sticky bottom bars. The launcher only hides when `body[data-sticky-buy-bar="visible"]` (or `html[data-approval-bar]`), and **only `StickyBuyBar` in `src/components/page-system/interactive.tsx` sets that attribute.** Every other phone sticky bar never tells the launcher it exists, so the bubble sits on the button. Found (fixed/bottom-0 bars with no signal):
- `src/pages/Index.tsx` (home "Start in the Studio" bar, the one in Austin's screenshot)
- `src/components/product/MobileStickyCart.tsx` (shared; used by many product pages)
- `src/components/collections/CollectionKit.tsx`, `src/pages/seo/CoolBusinessCards.tsx`, `src/pages/seo/MiniBusinessCards.tsx`
- `src/components/shared/concept-results/ConceptQuoteBar.tsx`, `src/pages/PublicQuote.tsx`
- `src/components/product/metal/MetalConfigurator.tsx`
- Product pages with their own bars: SquareBusinessCards, HolographicBusinessCards, FlatSpotUVProduct, CustomPlasticProduct, CircleOvalBusinessCards, EssentialPlasticProduct, EssentialFlatFoilV2, nfc/NFCPlasticProduct, nfc/NFCWoodProduct, RoundedCornerBusinessCards, ThickUncoated32pt, CustomThickProduct, RaisedFoilSoftTouch, CustomSpotUVProduct, TriplexBlackCore32pt
- `src/routes/guides/comparisons/peppermint-vs-moo-vs-vistaprint.tsx`, `src/routes/guides/sizes/stationery-and-specialty.tsx`
Grep again for every `fixed` + `bottom-0` / `inset-x-0 bottom` on storefront phone breakpoints in case I missed some.

## The fix: one bottom slot, chat lives inside the bar
Don't just hide the chat (live-chat visitors are our most likely closers) and don't stack the bubble above the bar (two floating things on a phone looks cheap). When a sticky bar is on screen, the chat moves INTO the bar as a quiet square icon button at its right end. When the bar slides away, the floating bubble comes back. One element at the bottom, always.

1. **New shared primitive `src/components/layout/MobileBottomBar.tsx`.** Props: `visible`, `children` (the bar's main CTA content), `chat?: boolean` (default true). It:
   - renders the fixed bar (keep the current look: `border-t bg-background/95 backdrop-blur`, slide in/out with translate-y, `md:hidden`, `inert` + `aria-hidden` when hidden, bottom padding `env(safe-area-inset-bottom)`, lifts above the cookie banner using the same `--cookie-banner-h` logic StickyBuyBar already uses);
   - while visible, sets `body[data-bottom-bar="visible"]` and `--bottom-bar-h` (ResizeObserver) and clears both on hide/unmount (ref-counted so two bars can't fight);
   - when `chat` is true and the launcher isn't hidden for this route (`launcherHidden(pathname)`), renders `<ChatDockButton />` as the last child, same height as the CTA (40 px today), 40×40, rounded to match the CTA radius, `border border-border bg-card`, favicon mark 22 px, unread badge (same coral dot, 9+ cap), `aria-label` "Open chat" / "Open chat, N unread", `onClick={openChat}` + the same preload-on-intent handlers. Gap 8 px between CTA and chat button; CTA keeps `flex-1`.
2. **`ChatDockButton`** lives in `src/components/chat/` and imports only `chatBus` (keep the launcher's "tiny by design" rule: no messenger code in the bar).
3. **`ChatLauncher`**: hide the floating dock while `body[data-bottom-bar="visible"]` OR the existing `data-sticky-buy-bar` / `data-approval-bar` signals. Fade/scale the swap (150 ms, respects reduced motion) so the bubble visibly "moves into" the bar rather than blinking. The preview bubble (`bus.preview`) and proactive nudge must not pop up while docked; queue them until the floating launcher is back, or show the nudge as the unread dot only.
4. **`StickyBuyBar`**: render through `MobileBottomBar` on phones so it gets the docked chat button too (keep its desktop docked-under-header behaviour and its existing `data-sticky-buy-bar` attribute for back-compat).
5. **Migrate every bar in the list above** to `MobileBottomBar` (or `MobileStickyCart`, which itself becomes a thin wrapper on `MobileBottomBar`). Keep each page's own CTA text, price, analytics events and show/hide threshold exactly as they are. Home bar: keep "Start in the Studio" and `track("sticky_cta_click")`, add the chat button at the right.
6. **Pages with a bar that should not show chat** (checkout-style moments where the bar is the pay step, e.g. PublicQuote pay bar if it is one): pass `chat={false}` AND hide the floating launcher there via the same attribute, so nothing overlaps either way. Use judgment and list which pages you set this on.
7. **Dashboard (`.chat-launcher-dock--dash`)**: leave as is unless a dashboard bar overlaps; if one does, same treatment.

## Guard test (fails the build)
Playwright/fixture test at 390×844 and 375×667: for the home page and at least 6 representative pages from the list (one product page using MobileStickyCart, one with its own bar, CollectionKit page, an SEO page, a guide, PublicQuote fixture), scroll until the bar is visible, then assert:
- no two `position: fixed` elements in the bottom 160 px overlap (bounding rects);
- `[data-chat-launcher]` (floating) is not visible while a bar is visible, and the docked chat button is;
- `document.elementFromPoint` at the centre of the bar's main CTA hits the CTA;
- scrolling back up hides the bar and brings the floating launcher back.
Add the rule to `AGENTS.md` / `mem://` as **"Storefront one-bottom-slot law: on phones at most one fixed element at the bottom; any sticky bar uses MobileBottomBar; chat docks into it."**, plus a lint-style unit test that fails if a new storefront file adds `fixed` + `bottom-0` outside `MobileBottomBar`, the cookie banner, the messenger panel and drawers.

## Report back
- Every bar you found and what you did with it (migrated / chat off / left alone and why).
- Screenshots at 390×844 of: home with the bar showing (chat docked), home at the top (floating launcher), one product page with the bar, one with unread badge on the docked button.
- Guard test result.
