# Lovable Prompt: FOOTER-GRID-1 (balanced storefront footer, cleaner groups, footer semantics)

> Austin flagged the desktop footer: the Business Cards column (16 rows) and the Learn column (20 rows) run far longer than their neighbours, leaving dead space under the short columns. The fix is regrouping, not hiding links: every link that matters for crawl paths and AI answer engines stays visible on desktop, in the server-rendered HTML. While we're in there: remove duplicate links, give each group a clear home, and add proper footer semantics.
>
> Measured from the live SSR HTML of `/business-cards` (16 Nov): 106 footer links. The same URL appears twice for `/business-cards`, `/business-cards/painted-edges`, `/business-cards/plastic`, `/business-cards/metal`, `/business-cards/nfc`, `/guides` and `/returns`. Group headings are `<h3>` with no `<h2>` above them, there are no `<nav>` landmarks, and the Instagram/YouTube icon links have no accessible name.

**Design quality directive:** Build this with Apple/Stripe footer discipline: an even grid, every column ending within one row of its neighbours, one link style, nothing unfinished-looking. Austin's rules: symmetry and balance, no orphaned single words, WCAG AA contrast in light and dark themes without hurting the look.

---

## Before you build (verify first)
- Open the footer component (`Footer.tsx`, the one with `learnLinks`) and the shared nav data it reads. If the footer link lists come from the same data as the header mega-menu, **change only the footer's arrangement**. The header menu must not change.
- Footer labels are i18n keys (`learnLinks.label:*` etc.) feeding the locale bundles. Keep every existing key that survives. For new group headings, add keys the same way existing ones are added, so the locale bundles pick them up. Don't hard-code English strings outside the i18n system.

---

## The new structure (desktop ≥1024px)

A 6-column grid, two rows of groups, with the existing newsletter block above and the existing bottom legal bar below.

### Row 1: products
| Columns | Group | Links (existing URLs, unchanged) |
|---|---|---|
| 1–2 (spans two columns) | **Business cards** (heading links to `/business-cards`) | Sub-label *Paper*: Raised foil, Raised spot UV, Dual raised, Flat foil, Letterpress, Painted edge, Black edge, Silk, Soft touch, Pearl & cream, Kraft. Sub-label *Beyond paper*: Plastic, Metal, Wood, NFC. The links flow across the two sub-columns so both end within one row of each other (Paper continues into the second sub-column, then *Beyond paper*). Drop the separate "All business cards →" row; the heading already links there. |
| 3 | Cards & stationery | unchanged (8) |
| 4 | Marketing & signs | unchanged (6) |
| 5 | Wedding & events | unchanged (6) |
| 6 | Packaging & labels | unchanged (7) |

Below row 1, the existing inline link row: Quick ship →, All products →, Custom quote →, plus **Holdover cards →** (moved here from Design services).

### Row 2: craft, services, help
| Column | Group | Links |
|---|---|---|
| 1 | Finishes | Foil, Spot UV, Embossed business cards, Pressed finishes, Thick stock, Painted edges → **remove** (duplicate of Painted edge above), Shapes, Black. So 7 links. |
| 2 | Materials | All materials, Wood & eco, Paper library, Foil library, Ink library, Curated CMYK, Packaging substrates. **Remove** Metal, Plastic and NFC / Smart here (same URLs as Beyond paper). Remove the second "Guides". Fold *Libraries* into this one group (no second sub-heading needed). |
| 3 | Design services | Press-ready redraw, Logo reinterpretation, Identity for print, Business card artwork, Stationery suite artwork, Wedding suite artwork, Label artwork, Packaging artwork, Poster & edition artwork. Remove the gap and the three stray links below it (moved, see below). |
| 4 | Learn | Guides, Glossary, Print FAQ, How it works, File setup guides, Blog, For AI agents |
| 5 | Help | Book a consultation, Contact us, Turnaround & shipping, Proofing & approval, File requirements, Returns & refunds |
| 6 | Company | About, Clients, Client notes, Case studies, Identity studies, Quality promise, Trade program |

Bottom legal bar: remove "Returns & Refunds" (now in Help). Keep Privacy, Terms, Impressum, Cookies and everything else in it as is.

Result: every column in a row ends within one row of its neighbours. If a translated locale makes a column wrap longer, that's acceptable, but labels must not break into two lines at 1280px in English.

### One link style
The top product groups currently use the muted grey link colour while row 2 uses a brighter one. Use **one** link token for all footer links, with AA contrast (≥4.5:1) against the footer background in both light and dark themes; hover goes to `text-foreground`. Group headings share one style; sub-labels (*Paper*, *Beyond paper*) use the existing small caps label style.

---

## Tablet (768–1023px)
Three columns per row: the Business cards group spans the full first row's width with its two sub-columns, then the other groups flow 3 across. Keep everything visible.

## Mobile (<768px)
- Newsletter and the Quick ship / All products / Custom quote / Holdover cards row stay visible at the top.
- Each group becomes an accordion using native `<details>`/`<summary>` (or an equivalent where **all links are in the server-rendered HTML even when collapsed**; never mount them only on tap). Business cards is open by default; all others closed.
- Tap targets ≥44px tall; the chevron rotates; no layout shift on open.

---

## Semantics (SEO / AEO / accessibility)
1. Keep the single `<footer>` element.
2. Add a visually hidden `<h2>` ("Site directory", via i18n) at the top of the link grid so the group `<h3>` headings have a parent.
3. Wrap each group in `<nav aria-label="{group name}">` containing a `<ul>`; one `<nav>` per group is fine.
4. Instagram and YouTube icon links get `aria-label` ("Print Peppermint on Instagram" / "…on YouTube") and `rel="noopener"` with `target="_blank"`.
5. All footer links stay plain `<a href>` internal links in the SSR output (they are today; keep it that way).

---

## Edge cases
1. Locale routes (`/de`, `/fr`, `/es`, `/it`, `/nl`, `/pt`): same grid, translated labels; long German labels may wrap to two lines but must not overflow the column.
2. Dark theme and light theme both pass the contrast rule above.
3. The chat bubble ("Questions? We're here") must not cover any bottom-bar link at 1280×800 or at 390px wide.
4. No horizontal scroll at 320px.
5. Pages that render a reduced footer (if any, e.g. checkout or quote pay pages) are not changed.

---

## Build sequence
1. Verify where the footer link data lives and whether it's shared with the header menu (report it in one line).
2. Regroup the footer data and remove the duplicates listed above (URLs unchanged; no redirects needed).
3. Build the desktop 6-column grid with the Business cards span.
4. Build the tablet and mobile layouts (`<details>` accordions on mobile).
5. Add the semantics (`<h2>`, `<nav>` groups, icon labels) and the single link style.
6. Add i18n keys for new headings ("Help", "Company", "Site directory") using the existing pipeline.
7. Test: SSR HTML of `/` and `/business-cards` contains every footer link, with each URL once (except the legal bar); render at 1440, 1280, 1024, 768, 390 and 320px in light and dark; screenshot each width into the report.
8. Write `docs/footer-grid-1-report.md` (what changed, link count before → after, screenshots, contrast numbers).
9. Run the full build and fix until it passes.

---

## Do NOT change
- The header and its mega-menu, or any nav data the header reads.
- Any link URL or route (this is regrouping only; no new pages, no redirects).
- The newsletter form's behaviour or its submit endpoint.
- The bottom bar's language/currency switcher, logo or legal links (other than removing "Returns & Refunds").
- The chat bubble component.
- Checkout, quote, admin and portal layouts.
- Do not publish. BUILD ONLY; Austin publishes.

## Future (NOT building now)
- A distinct label for "Wood & eco" vs "Wood" if those hubs are ever merged.
