# /packaging elevation (PKG-2): status

Owner: Cowork packaging chat. Started 2026-10-03 ~21:15 UTC on Austin's request ("AI-looking, lazy images; quick typography; sexify it to brand level").

## State (2026-10-04 ~11:15 UTC): BUILT in preview, verified, ready for Austin's publish
- PKG-2 finished: commit `2f8a288`, 11.4 credits. Message `umsg_01m41w312we2qa36ctsz75mbgy`.
- Images landed in `src/assets/packaging-v2/` (800/1600 WebP via asset.json; Lovable used the fallback path, not Supabase storage). Old `packaging-r33` images deleted.

## Verification (Cowork, in Austin's browser pane on the authenticated preview)
- Raw server HTML (no JS): title, canonical, H1 correct; 12 H2s; JSON-LD = CollectionPage, ItemList, BreadcrumbList, FAQPage (13). All 4 story captions and frames present in the server HTML. Hero preloaded (preload link appears twice: harmless duplicate, fix in a later pass).
- H1 72 px with the gold "tag to box" accent; H2s 52 px at 1440, each with one serif accent; numbered kickers 01–10.
- Contrast (computed, text over the actual band colour): lowest pair 6.1:1 (CTA label), then 7.66:1. The old near-black-on-plinth bug is gone.
- No "→" left in the page copy. All images load (no broken images at 1440 or 390).
- 390 px: no sideways scroll; the budgets table stacks into cards; H1 44 px.
- Repeats: the five kit-ladder thumbnails reuse tile images (that was in the spec); no other repeats.
- Page height ≈ 22.7k px at 1440 (story section ≈ 3.5k, which is the pinned scroll).
- **Not verifiable from here:** the pinned story's step-change (the browser pane was hidden, so IntersectionObserver didn't tick). The code logic is sound (4 markers × 80vh, centre-line observer, CSS cross-fade at ≥1024 px). Austin should scroll it once on a real screen.
- Raw HTML is 440 KB, mostly the 144-row case-study seed; PERF-2 trims it.

## Open / later
- Lovable didn't run Lighthouse or the 768/1280/1920 orphan sweep. Do them after publish, together with the Speed Team re-measure.
- Optional PKG-2b: dedupe the hero preload; consider swapping the kit-ladder thumbnails to crops that aren't also tiles.
- Hero seal still reads slightly wax-like; re-render only if Austin objects.
- Sitewide typography: separate job after the font purchase.

## Imagery
- 25 Nano Banana Pro 2K renders (Higgsfield reports them as nano_banana_2) for one fictional brand, **HALDEN**. Board: `packaging-v2-imagery-board.jpg`. 11 rejects were re-rendered. About 36 images in total, roughly 90–110 credits.

## Font licensing summary (2026-10-03)
[line removed: personal]
- Recommended buy: Arizona Flare Complete (D+W+S+V) €2,261.25 + Diatype Essentials (D+W+S+V) €1,809 + Subcontractor 10% ≈ €4,477 excl. VAT. Invoice the US entity.
- Ask licensing@abcdinamo.com first:
  - Does Web cover the same-domain portal and admin?
  - Does it cover subdomains?
  - Does Satori OG rendering need a separate licence?
  - Do contractors count toward headcount?
- Creative Market lookalikes: not recommended.
- **Risk:** Pangram company licences run for 1 year, and the customer-facing Studio type library (26 Pangram families) needs app rights. Verify both.
