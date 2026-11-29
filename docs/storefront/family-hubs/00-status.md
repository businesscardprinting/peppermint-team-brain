# Family hubs (/stationery, /marketing-print): status

Owner: Cowork chat (Austin, Sat 31 Oct ~22:20 UTC): "these prod cat pages have either missing card images or placeholders repeated… make new on brand images to fill these spaces and send any other final polish to lovable".

**Stage: BUILT, waiting for Austin's publish.**

## Audit (live, 31 Oct 22:25 UTC, 1440 + 390, dark)
- /stationery had empty Greeting and Announcement tiles. Notecards, Thank-You and Holiday shared one photo. The hero was text only, a loose "personal stationery" line sat above the grid, and Envelopes was orphaned.
- /marketing-print had four tiles showing the hero's Lisbon postcard, all with the same copy. Its "recent projects" were 117 business cards, the design callout said Wedding suite artwork, and the rack card size was wrong.
- Both pages loaded 11–14 MB of images.

## Shipped (preview)
- **Images:** 10 Higgsfield renders, stored in `ai-visualizer/portfolio/family-hubs/` as 1600 + 800 WebP (FH-IMG-1, `umsg_01m6a1e3r2fg2a8e1wsmcetfb4`, 20/20 verified). About 26 Higgsfield credits.
- **FAMILY-HUB-POLISH-1** (`umsg_01m6a1s42tfh6byz6830w2wxn8`), sent 22:38 UTC on Austin's "send it now". Built ~23:15, commit `1351ef35`, 8.5 cr.
  - /stationery: 8 tiles in 4+4 (new Personal Stationery tile), each with its own image and two lines of copy. Hero image added.
  - /marketing-print: 3+3, 6 unique images. Recent projects hidden: fewer than 3 marketing studies exist. Callout → /design/press-ready-redraw (Lovable read poster-edition-artwork and found it is for art editions).
  - Sections reordered. Image weight 14.3 → 2.1 MB and 11.2 → 1.0 MB.
  - 15/16 tests pass. The failure is the old Quick Ship STD-BC-NATURAL coverage test, unrelated.
  - Cowork preview check (23:25, DOM in the built-in browser; the pane was hidden, so no screenshots): grids, unique images, equal card heights, callout, no overflow at 390.

## Next
1. Austin: publish, then purge Cloudflare (purge_everything) and spot-check live.
2. Later: once real postcard, folder or poster case studies exist, the marketing "recent projects" section comes back on its own. Separate job: the Quick Ship STD-BC-NATURAL test.
