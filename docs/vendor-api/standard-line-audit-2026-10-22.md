# Standard line audit — what already exists (22 Oct 2026, repo HEAD b9a03ffe)

Checkout paths:
- **Business cards:** `pricing.ts` / `pageLadders` tiers with a cart box.
- **Everything else:** `BuyNowConfigurator` + `BUY_NOW_CATALOG` (`live` sells to everyone; `preview` sells when the DB flag `buy_now_v1_live` is on, which it is (true since 5 Oct), so preview = public; `staged` shows a "from" card into a prefilled quote; `proposed` is hidden).

## Austin's list, verified
| Family | Page | Ladder | Notes |
|---|---|---|---|
| Black edge (triplex black core) | `/business-cards/thick/layered-black-core` | `triplex-layered` 500/$126, 1000/$171 | Not in the Buy Now feed |
| Foil Worx (flat hot foil, 6 colours) | `/business-cards/foil/hot-foil-stamping` | `essential-flat-foil` 500/$210, 1000/$235, 2500/$530, 5000/$1000 | Not in the feed |
| Painted edge | `/business-cards/painted-edges` | `essential-edge-painted` 250/$200, 500/$250, 1000/$370 | Colour count conflict: 6 in pricing.ts vs 16 on the page |
| Raised foil | `/business-cards/foil/raised-foil-soft-touch` | 100/$150, 250/$195, 500/$260 (both sides 200/270/350) | `essential-raised-digital-foil` ladder is orphaned |
| Raised spot UV | `/business-cards/spot-uv/essential-raised-spot-uv` | 100/$145, 250/$190, 500/$240 (both 165/220/280) | Weight conflict: 20pt vs 16pt |
| Silk | `/business-cards/classic/silk` | 100/$101 … 10000/$550 | |
| Suede / soft touch | `/business-cards/classic/soft-touch` | 100/$113 … 10000/$624 | No "suede" slug (velvet/soft-touch 301 here) |
| Brown kraft 18pt + white/CMYK | `/business-cards/wood-eco/kraft` | `essential-kraft` 100/$39 … 2500/$169; +$15 white, +$25 colour + white | **Confirmed live.** `kraft-foil` ladder orphaned (route 301s to hub) |

## Gaps (no page or no Standard ladder)
- **Business cards:** dual raised; pearl or cream business cards.
- **Labels and stickers:** plain CMYK roll labels and bumper stickers. The `/labels` and `/stickers` hubs are quote only; only foil labels/stickers/seals have ladders.
- **Boxes:** only foil/Signature ladders exist (staged).
- **Not on the site at all:** banners, roll-ups, signs, posters, trading cards.
- **Brochures:** none. Flyers and folders are quote only. `STD-FOLDER` is proposed, and `/folders` duplicates `/presentation-folders`.
- **Greeting and announcement cards:** no pages. No Standard thank-you cards or invitations (Signature only).
- **Books and bookmarks:** booklets/perfect-bound are a quote at `/books` (which collides with the `/book` consultation page). `STD-BOOKMARK` is proposed, but `/bookmarks` doesn't exist.
- **Dead links:** `STD-MENU-*` points to `/menus` and `STD-TENT*` to `/table-tents`; neither route exists.
- Postcards already carry 12 Standard SKUs (incl. raised foil, foil, painted edge, black core); `STD-PC-DUAL` is proposed.
- Notecards (7 STD) and business holiday cards (4 STD) have buy boxes.
- Envelopes, letterhead and hang tags (5 STD) are preview, so they're buyable.
- None of the business-card Quick Ship ladders except raised foil, raised spot UV and painted edge are in `BUY_NOW_CATALOG`, so they're not in the merchant feed and have no server price check.

## Cannibalisation guidance for wave 1
- Add raised, dual and edge options to existing pages (postcards, notecards, holiday cards, hang tags) rather than new "luxury postcards" or "raised greeting card" pages.
- New pages only where nothing exists: dual raised business cards, greeting cards, announcement cards, a Standard invitations / save-the-dates tier.
