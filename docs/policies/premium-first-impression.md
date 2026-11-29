# Policy: brand standards — premium first impression and the design bar

Canonical. Every chat, agent and Lovable prompt that touches anything a customer sees (site, Studio, portal, emails, quotes, social, renders) reads this first. Summarised at the top of `claude/agent-ops/standing-overrides.md` (2026-10-05).

## 1. Who we are in the customer's mind (Austin, Cowork, 2026-10-05)
"We have standards, we have guidelines, and that's what keeps our brand personality well placed in a premium space in the customer's mind. Think of Apple... not completely. We do have a kind of Pinteresty, Etsy vibe too."
- **Premium, considered, confident.** The Apple benchmark is about restraint, finish and certainty, not a cold tech look.
- **Warmth is part of it.** Pinterest/Etsy: tactile, made by people, a little personal. The brand used to be softer, more playful and more feminine; it got more serious as custom and complex work grew. Keep a trace of that warmth; never sterile.
- **Act as the brand manager.** Picky by default. SEO/AEO, speed, conversion and growth work all happen inside these standards, never at their expense.

## 2. The design bar: never ship these (Austin's pet peeves)
Check every surface against all six before sending or publishing. Any one is a fail.
1. **Unbalanced.** Uneven weight, ragged alignment, crowded on one side, inconsistent spacing.
2. **Lazy.** Default components, generic templates, filler copy, stock-looking images, "good enough".
3. **Low contrast.** Text or controls that don't meet WCAG AA, in light and dark mode — solved without making it ugly.
4. **Bad typography.** Wrong scale, too many sizes or weights, orphans (single word on the last line), bad leading, cramped tracking, mixed styles.
5. **Boring.** Nothing a designer would stop for. Every page needs one moment of craft.
6. **Wrong hierarchy.** More than one thing shouting; the primary action or message isn't obvious in one glance.

## 3. No price-led lines on first-impression surfaces (2026-10-05)
"We're not a business cards from $29 kind of place, even if that's possible with our simple shit. That screams VistaPrint vibes... We would never lead with something like this."
1. **Homepage hero, Studio, composers, header, announcement bars and pop-ups never carry prices, "from $X" lines, cheapest-tier anchors or sale language.** They lead with craft, the work and the brief field.
2. **Prices live where people are deciding:** buy boxes, product and hub price tables, the homepage "What things cost" section further down, the FAQ and its schema. SEO/AEO price coverage is met there.
3. **A computed "cheapest across every ladder" number is never a headline.** A "from" price names the product and quantity it belongs to.
4. Done: HERO-PRICE-1 (Lovable, sent 2026-10-05 ~10:00 UTC, `umsg_01m45q6q7gft5sdxdd7eqrftre`) removes the doors row from the hero and retires `home_door_click`; it overrides FOCUS-1's "keep the doors as a quiet row". Preview only until Austin publishes.

## 4. Related rules
- No fallback/instability messaging on first-impression surfaces (standing overrides, 2026-10-03 night).
- Real Peppermint logo on every customer deliverable (`claude/policies/brand-on-every-deliverable.md`).
- Voice: `austin-brand-voice` skill and `voice-and-publishing`.

## 5. Layout balance: symmetry, balance and order (Austin, Cowork, 2026-10-05)
"I like symmetry, balance, and order... Don't have two bullet points be two lines long and one be one line long. It just drives me nuts."
1. **Columns = items.** A row of N siblings uses N columns; never an empty column.
2. **Centre an incomplete row**, or start it exactly on the section heading's edge.
3. **Sibling line parity.** Sibling titles, check items and bullets render the same number of lines at every breakpoint (if two wrap to two lines, the third does too); bodies differ by at most one line. Fix by copy length first, then `text-wrap: balance` and equal title slots.
4. **No orphans** on headings, card titles or button labels.
5. **No empty image slots.** Never a grey placeholder box: use a real image or drop the slot for all siblings.
6. **One container edge and the 8-pt rhythm** for section padding.
7. **FAQs:** one component sitewide, heading and accordion centred together in a narrow column (decided 2026-10-05, BN-6).
Built into the site by BN-6 (Lovable, sent 2026-10-05, `umsg_01m45vrqdbemy9cpmy9856nw5b`) with a Playwright balance test; rules also go into the repo's `AGENTS.md`.

## 6. Product line structure on the storefront (Austin, Cowork, 2026-10-05)
"We're not Kinkos. We're not fucking Vista Print... when they zig, we want to zag."
1. **Standard ("ready to order", ships in about 4 business days):** elevated stocks only — silk laminated, velvet soft-touch, pearl, recycled kraft with white ink, natural uncoated, 32pt black core, painted edge, raised foil, raised spot gloss, hot-stamped foil — plus a classic 16pt smooth matte / high-gloss UV. Fixed prices, in Google Shopping where they hold up against the market.
2. **Signature ("made to order"):** exotic papers, Colorplan, duplex, hot foil in 40 colours, emboss/deboss, die cutting, edge painting, mixed and matched, coordinated across a suite (card, note card, postcard, folder all matching). Shown as "from" prices that open a prefilled quote, with the Studio and the plain quote form as equal doors.
3. **No commodity flyers, sell sheets or cheap folders as Buy Now.** Those are quote-led.
4. Pricing basis for Standard is the real trade cost (price book: `claude/buy-now/01-buy-now-everywhere-status.md`); price changes to live products are Austin's call.
