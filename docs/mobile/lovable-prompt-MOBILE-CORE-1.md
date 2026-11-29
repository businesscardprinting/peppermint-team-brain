MOBILE-CORE-1 · Phone-first money path: quote → cart → checkout → customer portal → core storefront pages. One thumb, on the go.

Why: Austin, 17 Oct: "A lot of people are on their phone, whether they're in their customer account, on the quote page ready to check out, on the cart page ready to check out, or on the front end of the site. The whole site needs to be extremely mobile-friendly... the better we serve that need, the more money we can make." Picture a buyer in a car between meetings, one hand, thumb only, patchy 4G. Desktop traffic is still the majority, so desktop must not regress. Front end only: no migrations, no new tables, no cron, no edge-function schema changes, no pricing or Stripe changes.

Builds on QUOTE-MOBILE-1 (built 16 Oct, not yet published): keep everything it did on the public quote page and add only what's listed under §2. Don't redo or fight it.

## 0. Audit first (report in your reply, then build in the same turn)
Render each page below at 375×812 and 390×844 (light + dark) and 1280 desktop. List per page: horizontal overflow, tap targets under 44 px, text under 16 px on inputs (iOS zoom), hidden or off-screen primary buttons, layout jumps, slow first image. Fix everything you list.

## 1. Global (all customer-facing pages)
- Header on phones: logo, cart icon with count, account icon, menu. Thumb-reachable. Menu opens as a full-height sheet with large rows; the 6 most used destinations first (Business cards, Quotes/My projects, Samples, How it works, Contact/Text us, Account).
- One persistent way to reach a human on phones: a small "Text us" / "Call" pair that opens sms:/tel: to (214) 702-8404. It must not cover the sticky checkout bars; hide it on pages that already show a sticky action bar.
- Safe-area insets everywhere (`viewport-fit=cover`, env(safe-area-inset-*)) so bottom bars sit above the home indicator. Inputs ≥16 px font. Correct `inputmode`/`autocomplete` on every email, phone, name, address and postcode field. Images lazy-load with sizes/srcset.
- Keep the code PWA-ready (no assumptions that break in a standalone display mode). Don't add a manifest or service worker in this job.

## 2. Public quote page, on top of QUOTE-MOBILE-1
- First screen sells: the recommended option's photo full width, then the headline, the price for the picked quantity, and "Check out". No scrolling needed to see the price and the button.
- Group quotes (option has `sets` > 1, GROUPQTY-1): show "about $350 a person · 10 people" under the total, and on the quantity pills "250 each · $3,495". Computed from qty/sets, never typed. Test with QR-2026-1441 (sets 10, tiers 1,000 / 2,500 / 5,000).
- "What's included" as a short checklist from the option's Included spec, collapsed to 3 lines on phones.
- Trust row under the bar actions: Proof before print · Quality guarantee · Shipping included (only when the option says so).
- Under the sticky bar: "Questions? Text Austin" (sms:) and "Book a call" (/book). Small, never competing with Check out.

## 3. Cart and checkout handoff
- Cart lines as cards: thumbnail, plain-words name, the 2–3 options that matter, qty stepper with 44 px targets, line total, remove as a quiet text button with undo.
- Sticky bottom bar: subtotal + "Check out". Promo code collapsed behind "Have a code?".
- Address and phone form (where we collect it before Stripe): single column, autofill-friendly, inline errors next to the field, keyboard "Next" moves field to field, no layout jump when the keyboard opens.
- Keep the existing Stripe hosted checkout exactly as is (Apple Pay / Google Pay come from Stripe).

## 4. Customer portal (dashboard)
- Home on phones: the one thing that needs them now on top (approve a proof, pay a quote, answer a question) as a big card with one button; then active orders, open quotes, quick reorder.
- Order detail: status timeline at the top in plain words, tracking link as a button, proof approval reachable with one thumb (Approve / Request changes as a sticky pair when a proof is waiting), messages thread with a composer pinned above the keyboard.
- Quote list and detail inside the portal reuse the public quote layout.
- Bottom tab bar on phones (Home · Projects · Messages · Account) if the portal nav doesn't already work one-handed. Your call; tell me which you chose.

## 5. Core storefront pages
Homepage, the business-cards hub, the top 5 product/configurator pages by mobile traffic (check page_views), /samples, /book and the quote request form. On phones: configurator choices as big tappable cards/pills, the live price and "Add to cart"/"Get a quote" in a sticky bottom bar, long copy collapsed, galleries swipeable. The quote request form: fewest fields first, file upload works from the phone's photos and files, phone field required (PHONE-REQ-1 rule).

## Do NOT change
Prices, pricing logic, tiers, Stripe settings or the checkout function; SEO titles, URLs, slugs, canonical tags or structured data; translations beyond new UI strings (add them to the i18n files, translate-on-save handles the rest); admin pages (separate job ADMIN-MOBILE-1); any data, RPCs or RLS. Firewall: nothing new may show vendor names, costs, margins, production locations or internal notes.

## Verify and report
Screenshots at 375 and 390 (light + dark) and 1280 for: QR-2026-1441 public quote, a cart with 2 lines, the portal home + an order with a waiting proof (use a test account / is_test data only), homepage, business-cards hub, one configurator. Confirm: no horizontal scroll at 320 px, every primary action reachable without scrolling back up, sticky bars never cover content or each other, desktop 1280 looks the same as before except deliberate fixes. Run the full `bun run build` (all prebuild guards plus the vite build) and fix until it exits 0. Use `Shell`/`FormMeasure` for widths and `chunkedIn()` for any `.in()` list. Report files changed and credits used.

Use existing components, tokens and patterns. If anything here conflicts with the current architecture, tell me before working around it.

BUILD only. Do not publish (Austin publishes).
