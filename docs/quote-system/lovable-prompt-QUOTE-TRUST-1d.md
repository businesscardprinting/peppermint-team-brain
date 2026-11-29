# QUOTE-TRUST-1d · "How we read your artwork": the 2D layer proof on the quote page + "book your press time"

BUILD only, no publish. Builds on QUOTE-TRUST-1 / 1b / 1c (queued just ahead of this; if they haven't run yet, build those first, then this). Small migration (one nullable jsonb column) + one Ops Bus action + front end + email copy. No AI calls, no cron. $0 run cost.

## Why (Austin, 22 Oct ~07:00 UTC)
"We used to just show them the Nano Banana Pro render, but we should definitely show them the 2D proof, with the different mask file layers broken out: 'this is going to be this foil, and this is going to be this Pantone colour…'. Make it clear that this is just a preliminary starting point. This is how we have understood and interpreted their artwork. Some of this process is AI-assisted or automated, so this is a starting point. If everything looks perfect, great. If not, you're going to have plenty of chances during proofing to make changes."

And the pay moment: "Book your time in the press calendar by choosing an option, choosing a quantity, and checking out. During proofing we make sure your design is optimized for the production plan: if the design needs a tweak, the paper needs to change, an emboss should become a deboss, or edge foil instead of edge paint… Paying doesn't mean we keep your money and send it to press without checks. Talented, experienced humans check your files, specs, design and brand so everything is in alignment. The goal is the most premium print humanly possible."

So before paying, the customer sees two things side by side: the **AI concept render** (the feel) and the **2D layer proof** (our read of their artwork: which part is which foil, which Pantone, what is debossed). Both are starting points.

## 1. Data: `quote_requests.artwork_read` (nullable jsonb)
Migration adds the column (no backfill). Shape:
```json
{
  "version": 1,
  "updated_at": "ISO",
  "note": "optional one-line note shown under the panel",
  "sides": [
    { "key": "front", "label": "Front", "trim_in": [3.5, 2], "base_image": "<storage path, bucket quote-attachments>", "paper_hex": "#1b1b1b" }
  ],
  "layers": [
    { "key": "foil1", "side": "front", "kind": "foil|ink|pantone|cmyk|deboss|emboss|letterpress|spot_uv|white_ink|edge|die|nfc|other",
      "label": "Matte gold foil", "spec": "e.g. Matte Gold · or PMS 361 C · or Blind deboss, multi-level",
      "swatch_hex": "#b08d57", "mask_image": "<storage path to a transparent PNG of just this layer, same pixel size as base_image>" }
  ]
}
```
- Edge / NFC layers may have no mask (`mask_image` null): show them as legend rows only.
- `spec` is customer-facing: our names only. Never vendor names, vendor foil codes that carry a maker name, costs or locations. (Plain colour names and Pantone numbers are fine.)

## 2. Ops Bus
- New action **`quote.set_artwork_read`** (`payload.artwork_read` as above, `payload.actor`). Validates the shape, that every image path exists in storage, max 2 sides and 10 layers, then writes the column. Allowed on quotes in `new / quoted / negotiating / reviewing / approved`. Logged like the other quote actions.
- `quote.set_options` accepts an optional `artwork_read` in its payload and writes it the same way.
- `agent_upload_ticket('quote', …)` must accept `image/png` with transparency (masks) if it doesn't already.
- Add both to `agent_quote_context` (the column) so agents can read it back.

## 3. Quote page: "How we read your artwork" panel
New component `src/components/quote/ArtworkRead.tsx` on `PublicQuote.tsx`, directly under the hero render area (before the options), only when `artwork_read` has at least one side.
- Eyebrow: `HOW WE READ YOUR ARTWORK` (same style as the other eyebrows).
- One short line: **"Our first read of your artwork, layer by layer. It's a starting point, made with help from AI and automation: a designer checks and rebuilds every layer after you order, and you approve the proof before anything prints."**
- Front / Back tabs (or side by side on desktop ≥ 1024 px). Each side shows the base image at trim proportion on a neutral well.
- **Layer legend** next to (desktop) or under (phone) the image: one row per layer with a swatch dot (`swatch_hex`; foil rows get a subtle metallic gradient, deboss/emboss a grey bevel icon, edge a thin bar), the label and the spec. Tapping/hovering a row **isolates that layer**: the base image dims to ~25% and the layer's mask shows in full at its swatch colour; tap again to show all. "Show all" chip resets. Keyboard and screen-reader accessible (rows are buttons with `aria-pressed`).
- Under the legend, a muted line: "Something read wrong? Tell us in a reply or text Austin at (214) 702-8404 and we'll fix it in the proof." (sms: link, same as the existing popover).
- Lightbox: clicking the image opens it large, with the same legend.
- 360 px: no horizontal scroll; legend rows stack; masks scale with the image. Light and dark themes. No layout shift while masks load (fixed aspect box). Lazy-load masks after the base image.
- Both the hero render pill (QUOTE-TRUST-1, "AI concept render") and this panel exist together; the render caption's "How it works ↓" still goes to `#after-you-order`.

## 4. "Book your press time" at the pay moment
- In `AfterYouOrder` (QUOTE-TRUST-1), change the heading to **"Checking out books your press time. Your designer takes it from there."** and add one short paragraph above the four steps:
  > We only take on so many projects a month, so checking out reserves your spot on our press calendar. Then a designer on our team checks your files, specs and brand, and optimises the design for production. If something works better another way (a different paper, a deboss instead of an emboss, edge foil instead of edge paint), we'll show you in the proof. Nothing is tooled or printed until you approve it.
- Step 1 title becomes **"A designer checks everything."** (body unchanged from QUOTE-TRUST-1 plus: "files, specs, design and brand, all in line with each other").
- The pay-CTA microcopy from QUOTE-TRUST-1 (`Proof first. Nothing prints until you approve it.`) becomes: **"Reserves your press time. Proof first: nothing prints until you approve."**
- Keep it calm: no countdowns, no "only X spots left", no scarcity numbers.

## 5. Emails
- `notify-quote-ready`: when `artwork_read` exists, the "ABOUT THESE IMAGES" block (QUOTE-TRUST-1) gets one more sentence: "On your quote page you'll also find our layer-by-layer read of your artwork (which parts are foil, which ink colours, what's debossed). It's our first read; your designer checks and rebuilds every layer after you order." plus a text link "See how we read your artwork →" to the quote page anchor `#artwork-read`.
- `renderQuoteMessageEmail` caption (QUOTE-TRUST-1 §8) stays as is.

## Guardrails
- No change to pricing, checkout, Stripe, quote state, access tokens or the no-login pay flow. `noindex` stays.
- Panel never shows on paid/closed/expired/not-found states.
- No vendor names, maker codes, costs or production locations in any customer string or in `spec`; add a server-side check in `quote.set_artwork_read` that rejects `spec`/`label` containing a name from `vendor_directory` (case-insensitive) or a `$` amount.
- i18n: new strings through the existing site catalogs and `i18nMailMessage`.

## Tests
- Migration + `quote.set_artwork_read` validation (bad shape, missing file, >10 layers, vendor name in spec → rejected).
- `ArtworkRead` renders with 2 sides / 4 layers; isolating a layer sets `aria-pressed` and shows only that mask; hidden when `artwork_read` is null or quote is paid.
- `AfterYouOrder` heading/paragraph copy; CTA microcopy.
- `notify-quote-ready` dry run contains the artwork-read sentence only when the column is set.
- Fixture-only preview route (preview host only, 404 on prod) showing a quote with a 2-side, 5-layer artwork read, and screenshots at 1440 px and 360 px in your report.

Run the full build and fix until it passes. Report files changed, the migration name, the new action's payload contract (copy it verbatim into the report so agents can use it), and test results.
