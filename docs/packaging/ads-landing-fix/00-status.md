# Packaging & Hang Tags ads landing fix · 00-status (13 Nov 2026, 06:10 UTC)

Kickoff: `00-kickoff.md`. Prompt: `lovable-prompt-PKG-LP-1.md`. Campaign 24297002637 stays ON ($9.20/day).

## Measured (12 Nov)
- **Scroll/CTA "zero" on /boxes/rigid-boxes is a tracking gap.** `PageSystemTracker` is mounted per page and is missing on every box page, /packaging, /hang-tags, /gift-tags, /postcards-flyers/postcards, /letterhead. Those pages show null `max_scroll_depth` and 0 CTA clicks in `ads_click_funnel` for everyone; pages with the tracker (foil, embossed, metal, home) do record scroll. So the 53 rigid sessions' behaviour is unknown, not proven bad.
- **Speed:** Lighthouse (DataForSEO, desktop, not US) on /boxes/rigid-boxes: server response 3.8 s clean URL, 3.4 s with `?gclid=`; LCP ~1.65 s both; 2.3 MB page weight; perf score 0.80–0.83. TTFB is slow either way from that location, so the gclid-specific cost is not proven by this test. Cache-key fix (ignore ad params) handed to the speed lane: `claude/command-center/inbox/2026-11-12-pkg-lp-speed-gclid-cache-key.md`.
- Live pages checked: rigid hero CTAs = Studio / $8 kit / person (no inline price step); "Fixed-price magnetic boxes" contradiction live; mailer, product and magnetic pages have no H1; mailer/product use default OG image + site twitter title; mailer/product say "Free shipping within the continental US" while quote-only; hang tags have a working cart ($395 cotton foil, $189 laminated).

## Shipped
- 12 Nov 21:42 UTC **PKG-LP-1 sent** (`umsg_01m78vdmhyfnh92c28y43883v2`, BUILD, no migration, $0/day): global tracker, `BoxQuickQuote` above the fold on 5 box pages via the existing quote intake with attribution and `submit_success`, CTA reorder, kit line reworded, contradiction, H1/meta, shipping line, hang-tag CTA attributes.

- 12 Nov 22:13 UTC PKG-LP-1 **built** (37 tests + full build pass, no migration; test session excluded from `ads_click_funnel`; report `docs/pkg-lp-1-report.md`).
- 13 Nov 06:06 UTC **LIVE** (publish `631bee89`, version `mwekivip`, Cloudflare purged 06:07). Checked with `?gclid=`: all 5 box pages 200, one H1 each, quick-quote present, contradiction gone, no free-shipping line on box pages.

## Pending
1. 14 Nov: confirm `scroll_depth` / `cta_click` rows now appear for /boxes/*, /packaging, /hang-tags in `ads_click_funnel`, and the first `quick-quote:` quote carries gclid.
2. (done 13 Nov)
3. Plan step 2 (no code): split ad group Rigid & Luxury Boxes 199350797886 into Rigid & Magnetic / Mailer / Product boxes with matching final URLs; "custom printed boxes" → EXACT to /boxes. Not done in this chat.
4. Austin decisions (defaults): packaging Buy Now prices + photos (default: quote-only, quick quote carries it); packaging first step (default: $8 kit reworded, done in PKG-LP-1); "custom printed boxes" (default EXACT → /boxes); free shipping on quoted boxes (default: neutral "included in the price we confirm" line, shipped in PKG-LP-1).
5. Judge 2 Dec and at ~300 clicks: quotes + kits + paid per $, by ad group, now with scroll data.
