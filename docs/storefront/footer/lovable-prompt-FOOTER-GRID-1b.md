# Lovable Prompt: FOOTER-GRID-1b (fix-ups before Austin publishes FOOTER-GRID-1)

> Review of the FOOTER-GRID-1 build (`docs/footer-grid-1-report.md`, `FooterDirectory.tsx`, `footerDirectory.css`) found four problems. One of them breaks the footer for part of the audience, so this lands before publish. Same files only; regrouping, URLs and i18n keys from FOOTER-GRID-1 stay exactly as built.

## 1. Desktop groups can render empty in some browsers (must fix)
Every group is a `<details>`, and only Business cards is `open`. On desktop the CSS relies on `::details-content` and `:not([open]) > nav { display:block }` to show closed groups. Browsers that don't support `::details-content` (Firefox, Safari before 18.4) never render the content of a closed `<details>`, whatever its CSS. Result: on those browsers, 10 of 11 desktop groups show a heading and no links.

**Fix:** stop using `<details>` for the groups.
- Markup per group: `<section class="footer-directory-group">` → `<h3>` (heading link where it has a path) → `<nav aria-label>` → `<ul>`. Always in the SSR HTML.
- Mobile (<768px) accordion: put a `<button aria-expanded aria-controls>` with the chevron next to the heading (the heading link stays a normal link, not inside the button). A tiny client state toggles a `data-open` attribute on the section. CSS hides the `<nav>` of closed groups **only inside the mobile media query**. Business cards is open by default; the others are closed. Before hydration, closed mobile groups are hidden by CSS; the links are still in the HTML.
- ≥768px: the CSS ignores `data-open` completely, so every group is always visible in every browser. Hide the toggle button on ≥768px.
- This also fixes a semantics issue: today the `<h3>` sits inside `<summary>`, which screen readers treat as a button, so the heading gets flattened.

## 2. Uneven line spacing between columns (design)
`.footer-products nav > ul` and `.footer-services nav > ul` use `min-height: 288px; justify-content: space-between`. That stretches the gaps in short lists (6 links) and squeezes them in long ones (9), so each column has a different rhythm. Remove the min-height and `space-between` on all lists. Every column uses the same link spacing (keep the 32px row), starts at the same top line and is allowed to end ragged. With 6–9 links per column, a ragged bottom is the correct, calm look; the big imbalance came from the old 16- and 20-row columns, and those are gone.

## 3. Link size too small
`.footer-directory` sets links to 12px. That's smaller than before and too small for a desktop power-user audience. Use the previous footer link size (the `text-body-sm` token that the old footer links used); keep group headings one step stronger (foreground colour, 500 weight) and sub-labels at their small-caps size. Re-check that no English label wraps at 1280px; if one does, tell me which one rather than shrinking the type.

## 4. Re-verify contrast at the new size
Re-measure link contrast after the size change, light and dark (it was 5.24:1 and 5.89:1; it should not change, but confirm).

---

## Tests (add to `footerDirectory.test.ts`)
- SSR HTML at desktop contains no `<details>` in the footer directory, and every group's `<ul>` is present.
- A test that renders with `data-open` absent on all groups and asserts the desktop CSS doesn't hide any `<nav>` (or an equivalent structural check).
- Re-render screenshots at 1440, 1280, 1024, 768, 390 and 320 in light and dark. Add a 1440 render with Firefox (Playwright `firefox`) as proof that all 11 groups show links.
- Mobile: tap Help → it opens, `aria-expanded="true"`; tap again → it closes.

## Build sequence
1. Swap `<details>`/`<summary>` for section + h3 + toggle button + nav in `FooterDirectory.tsx`.
2. Update `footerDirectory.css`: mobile-only collapse; remove min-height/space-between; restore the link size.
3. Tests and screenshots (including Firefox 1440).
4. Append a "FOOTER-GRID-1b" section to `docs/footer-grid-1-report.md` (what changed, Firefox screenshot, contrast).
5. Run the full build and fix until it passes.

## Do NOT change
- Group membership, order, labels, i18n keys or any URL from FOOTER-GRID-1.
- The header, shared nav data, newsletter, legal bar, chat bubble and the 160px desktop bottom clearance.
- Do not publish. BUILD ONLY; Austin publishes.
