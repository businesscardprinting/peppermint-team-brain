# Standard (Quick Ship) product pages: status

Rule: `claude/agent-ops/override-2026-11-16-standard-pages-buy-first.md`. Vendor/pricing history: `claude/vendor-api/00-status.md`.

## 16 Nov 2026 (Cowork, Austin)
**Shipped (built, not published):** QS-GREETING-1 + STD-AUDIT-1 + CTA-EDGE-1, commit `c495a96`.
- /greeting-cards: all 8 stocks/finishes buyable, configurator opens on Standard, Go further → Custom only for off-recipe picks, stale copy fixed, encouragement block.
- Silk gift-card slits removed from the cost recipe (only off-recipe option). The vendor's folded 7x10 base itself is ~$300+/100.
- Prices $390–$1,280 per tier; 14 of 24 tiers at 2.2x (amber). Table: Lovable `docs/qs-greeting-1-report.md`. Rollback `.lovable/pending/qs-greeting-1-rollback.sql`.
- CTA edge fix applies to every primary buy button.
- Audit: no Standard choice routes to a custom quote on any page; all live Standard pages read the price book.

**Pending:**
1. Austin: OK greeting-card prices before publishing (they are high: Suede 100 = $860, Natural 100 = $410). Options: publish as is, hold greeting cards back, or switch to a plainer folded card if STD-AUDIT-1b finds one.
2. STD-AUDIT-1b (`umsg_01m7jr0am5f7c9y46cbxpycztr`): Go further on hang tags / coasters etc.; cost + 2.5x/2.2x prices for menus, table tents, folders, bookmarks, coasters (stay quote-only); plainer greeting-card comparison; Offer markup on business holiday cards.
3. Austin: approve prices for those proposed products to switch them live.
4. EU: every STD-* SKU needs a Print.com route for EU orders. Not started.
