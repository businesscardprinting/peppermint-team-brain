# METAL-NFC-EXPLAIN-1 · Show customers how metal NFC cards are built (front end + quote page)

BUILD only. Do not publish. No price changes, no Stripe, no migration unless noted. Front end + static content only. AI cost: $0.

## Why
Customers expect "solid metal with a chip inside". That build doesn't work: NFC can't read through solid metal (the steel blocks and detunes the signal). Every metal NFC card we sell is a hybrid: a stainless steel face bonded to a back layer that holds the chip and antenna, and the card taps on that back layer. It costs more than plastic NFC because it is really two cards plus a chip, bonded and programmed. Right now the site doesn't show this clearly, and one guide page says the opposite. A big brand just asked for "solid metal NFC" with the tap prompt on the metal front, which is exactly the misunderstanding we need to fix before it reaches a quote.

Attached `metal-nfc-exploded-reference.png` is an art-direction reference only. Rebuild it natively in SVG/CSS. Do not ship the PNG.

## 1. New shared component: `MetalNfcBuild`
An exploded, isometric view of the card, built in inline SVG (target under 15 KB, no images, no video, no new libraries).

**Layers, top to bottom:**
1. **Stainless steel face.** Brushed-steel gradient with a faint "your name" engraving. Label: "Stainless steel face · laser engraved, colour filled or UV printed".
2. **Bond layer** (dashed outline). Label: "Bond layer · about 0.9 mm in total".
3. **Chip + antenna.** A thin coil running near the card edge, with a small coral chip. Label: "Chip + antenna · loaded with your link, locked, tap-tested".
4. **Back layer.** Dark, brushed look. Label: "Back layer · matched to the steel, or a contrast colour. This is the side you tap."

**Signal cues:**
- Grey arcs above the steel, with "Steel side ✕ Metal blocks the signal".
- Coral arcs below the back, with "Tap here ✓ Back layer: signal passes".

**Motion** (tasteful, Apple/Webflow-style, with zero layout shift):
- The layers start stacked as one card. As the section scrolls into view, they separate into the exploded view (IntersectionObserver, or CSS `animation-timeline: view()` with a JS fallback).
- After that, the coral arcs pulse on a gentle loop (about 2.4 s, opacity and scale only).
- With `prefers-reduced-motion`, show the exploded state, static.

**Variant toggle:** two small pills, "Hybrid · standard" and "Window build".
- The Window build shows a full steel card with a small rounded-square window set into the face under a contactless icon, holding the chip.
- Its labels:
  - "Taps on the front, right on the window."
  - "Smaller antenna, so hold the phone right on it."
  - "Ask us; priced per project."

**Brand and accessibility:**
- Rich black background (never muted grey). Coral `#FF584D` accent, gold `#c9a46a` for the italic word. Use the site's existing serif, sans and mono tokens, not new fonts.
- Text labels must meet WCAG AA contrast.
- Responsive:
  - At 390 px, the diagram stacks above a numbered 01–04 legend, and labels move into the legend so none overlap.
  - At 1440 px, the diagram sits beside the legend.
- `<figure>` with `<figcaption>` and a full alt description of the build.
- Legend items must have equal line counts at each breakpoint (Austin's rule: no two-line item next to one-line items) and no orphaned last words in the heading or lede.

**Section copy** (use as-is, through the i18n catalogs):
- Eyebrow: `METAL NFC · HOW IT'S BUILT`
- Heading: "Steel for the weight. *A back layer* for the tap."
- Lede: "NFC can't read through solid metal, so every metal smart card pairs a steel face with a finished back layer that holds the chip. Two layers and a chip, bonded as one card."
- Under the legend, one line: "Every order includes a designer who finalises your layout and rebuilds anything that isn't vector, a unique link on every chip if you want one, locked and tap-tested cards, proofs until you're happy, and US ground shipping."

**Before building:** search the codebase for any existing exploded/layer diagram of a metal NFC card (likely in a case study such as Futhark Studios, an NFC FAQ, or the `buy-now` NFC content). If one exists, upgrade it into this component and reuse it, rather than leaving two versions.

## 2. Where it goes
- **`/business-cards/nfc/nfc-metal`:**
  - The full section, placed right after the hero/gallery and before pricing.
  - Directly under the H1, add one answer-first sentence (for search and AI answers): "Metal NFC cards have a stainless steel face and a back layer that holds the chip, and you tap the back."
- **`/business-cards/nfc`:** on the metal tile/row, a one-line note "Steel face, tap on the back" linking to the section anchor `#how-its-built` on the metal NFC page.
- **`/business-cards/metal`:** where NFC is offered as an add-on, a short note: "Adding NFC means bonding a chip layer to the back of the steel. It's a different build, so it's priced as metal NFC." Link to the section.
- **Customer quote page** (`/quote/:id`): when an option's material or spec text mentions steel or metal **and** NFC, show a compact collapsed disclosure under that option: "How metal NFC is built". It opens a small version of the component (hybrid only, no toggle). Hidden when paid. No change to quote data.
- **Studio / estimator:** if the Studio or the self-serve configurator lets someone pick metal + NFC, show the same one-liner "Steel face, tap on the back" next to the choice.

## 3. Fix the wrong guide page: `/guides/metal/nfc-metal-business-cards`
It currently claims the chip is "embedded between the metal layers", that "metal doesn't block the signal", that cards are engineered "to transmit through the metal", and that the chip sits "near the center". All four are wrong, and they contradict our own `/business-cards/nfc` page, which correctly says steel blocks the signal.

Rewrite those passages to match this brief:
- Explain the hybrid build (the default).
- Explain the window build (a front tap, shorter range).
- Say which side to tap.
- Keep large foil or metallic floods off the antenna area on the back layer.
- Explain why it costs more than plastic NFC: "you're really getting two cards and a chip, bonded and programmed".
- Embed the component.
- Link to `/business-cards/nfc/nfc-metal` as the place to order. Keep the product page as the canonical page for "metal NFC business cards", so the guide doesn't compete with it.
- Update the guide's meta description to match.

## 4. FAQ (+ FAQPage structured data)
Add to the metal NFC product page and the guide. Keep exactly one FAQPage JSON-LD per page, merged with any existing FAQ.

1. **Can NFC work on a metal business card?** Yes, but not through the metal. The chip sits in a back layer bonded to the steel, and that's the side you tap.
2. **Which side of a metal NFC card do I tap?** The back layer. Hold it to the top of an iPhone or the middle of most Android phones for a second. Tapping the steel face won't read.
3. **Can the tap be on the metal front?** Yes, with a window build: a small insert set into the steel under your tap icon. The antenna is smaller, so the phone needs to be right on it.
4. **Why do metal NFC cards cost more than plastic NFC cards?** Each one is a steel card, a second card layer, a chip and antenna, bonded together and programmed one by one.
5. **Does the back have to look like plastic?** No. We match it to the steel, with a brushed or solid colour, or choose a deliberate contrast. Your design carries across both sides.
6. **Can every card open a different link?** Yes. Send a list and each chip gets its own link, locked and tap-tested. Same price as one link on all.
7. **Is there a battery?** No. The phone powers the chip when you tap.
8. **What if someone's phone doesn't tap?** Add a QR code to the back, and they can scan it instead.

## 5. Guardrails
- Do not change any price, ladder, tier or checkout. If you find hard-typed prices on these pages that disagree with the ladder (e.g. a "$595 for 100" headline next to a $1,195 table), list them in your report only. Pricing is a separate job (SMARTCARD-PRICE-2/2b).
- Firewall: no vendor names, countries, factories, freight or costs in any copy, alt text or file names.
- No external video and no new heavy assets. LCP/CLS must not regress on the three pages.

## Report
- Files changed, and where the component is used.
- Screenshots of the metal NFC page section at 1440 px and 390 px (both variants), the guide page, and a quote page with a metal-NFC option showing the disclosure (use a fixture/preview route, not a real customer quote).
- Confirmation that reduced-motion shows the static exploded state.
- List of any conflicting hard-typed price strings found (not changed).
- Run the full build and tests and fix until green.
