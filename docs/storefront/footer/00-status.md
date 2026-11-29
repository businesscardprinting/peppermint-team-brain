# Storefront footer: 00-status

Opened Mon 16 Nov 2026 (Austin, chat on footer layout). Owner: this chat.

## Decision (Austin, 16 Nov: "yes please all of the above")
- Regroup the footer into a balanced 6-column grid (Business cards spans 2 columns; Learn split into Learn / Help / Company). No desktop accordions or "see more"; mobile accordions keep their links in the SSR HTML.
- Remove duplicate links, one link colour (AA), add `<nav>` groups, a hidden `<h2>`, and icon labels.

## Findings (16 Nov, measured)
- The footer is server-rendered (106 links as plain `<a href>`). Crawlable.
- Real AI crawlers pass Cloudflare (ClaudeBot, GPTBot, OAI-SearchBot, Googlebot: thousands of 200s in 23 h); the challenges are mostly spoofers (ASN 396982 probing `/.env`).
- Open idea: user-triggered AI fetchers may be challenged. See `claude/command-center/inbox/2026-11-16-footer-grid-ideas.md`. Nothing changed in Cloudflare.

## Shipped: BUILT, NOT PUBLISHED
- **FOOTER-GRID-1** (sent 06:06 UTC 17 Nov, built ~06:22): regrouped grid, 106 → 99 links with no duplicate hrefs, semantics, contrast 5.24:1 light / 5.89:1 dark, 160px desktop clearance for the chat bubble. Review found that `<details>` groups would render empty on desktop in Firefox and Safari before 18.4, plus stretched spacing and 12px links.
- **FOOTER-GRID-1b** (sent 06:47, built 07:31, commit `c64539e`), verified in source:
  - Groups are section + h3 + nav + ul with a mobile-only toggle; no `<details>`.
  - Uniform 32px rows with ragged bottoms; links back to 14px (body-sm).
  - Contrast unchanged.
  - Firefox 1440 in both themes shows all 11 groups.
  - Live SSR response: 11 sections, 12 lists, 0 `<details>`.
  - At 1024px, five long labels wrap within their columns (Embossed business cards, Business Card Artwork, Stationery Suite Artwork, Wedding Suite Artwork, Poster & Edition Artwork). Accepted; no wraps at 1280/1440.
  - Report: `docs/footer-grid-1-report.md` (FOOTER-GRID-1b section); screenshots in `docs/footer-grid-1b/`.

## Pending (Austin-only)
- **Publish** FOOTER-GRID-1 + 1b together (the same publish carries whatever else is built in the queue). Then purge the Cloudflare cache (standing rule).
- Optional: eyeball the preview footer before publishing; I couldn't open the PNGs from here.

## Next (after publish)
- Re-fetch `/business-cards` with the `PeppermintAgent` UA: 99 footer links, 0 duplicate hrefs, `<nav>` × 12.
- Separate idea, not started: nested `</main></main>` fix; AI-fetcher Cloudflare check (inbox note).
