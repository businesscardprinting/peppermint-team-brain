---
name: speed-optimization-team
description: Austin's Speed & Performance team initiative — agent swarm to make printpeppermint.com load fast on every page (Core Web Vitals, page-weight budgets, image compression); read when site speed, performance, caching, image optimisation or page weight comes up
sources: [cowork]
aliases: [Speed Team, performance team, speed and optimization team, site speed push]
---
- [stated] Austin is putting together a speed and optimization team (agent swarm) to improve the speed of the whole app/website, every page, for UX and Google/AEO/LLM rankings, with a lens of scaling to millions of users globally
- [stated] Not proposing tearing everything apart yet; risky changes are OK in Sunday wee hours (when Americans sleep) but only with no outage
- [stated] Likes the idea of a per-page data budget in kilobytes
- [stated] Mostly uploads ~2K-resolution marketing images from Higgsfield and other image models; images must stay crisp on Retina/4K screens, likely delivered as compressed WebP
- [stated] Uses Squoosh / bulk-squoosh for manual image compression; on-the-fly compression should apply only to marketing uploads, never customers' print-ready files
- [stated] Fine with ~$30–45/month for Supabase on-the-fly image transforms (originals kept as masters, optimized WebP served); approved PERF-1 and PERF-2
- [stated] Wants Claude to handle Cloudflare changes for printpeppermint.com itself rather than him doing them in the dashboard
- [stated] Happy to pay for Cloudflare services (Workers, R2, CDN, security) for speed and security if Claude is confident of the ROI
- [stated] Doesn't care whether www or bare domain is primary; wants no downtime risk for front-end users from infra changes
- [stated] Wants infinite scroll (or a better-performing alternative) on the inspiration pages, and working pagination
- [stated] (Oct 2026) Wants every page "rocket fast", key pages first; if Lovable's hosting can't get there, open to moving to a dedicated server of our own
- [stated] (Oct 2026) Wants a branded "we'll be right back" error/maintenance page for outages, likely served via Cloudflare
- [stated] (30 Oct 2026) Speed work should focus on North America (primarily the US) first, the EU second
- [stated] (30 Oct 2026) Chose Ireland for the Lovable Cloud database by accident (closest to Berlin for quick dev review); regrets it but is unsure whether switching is worth it or would speed things up much
- [stated] (30 Oct 2026) Sees speed as the highest usability priority (phone and desktop) and is happy to pay for premium Cloudflare plans as a worthwhile investment
- [stated] Previously had Prerender.io set up via Cloudflare (through a programmer); cancelled it after bot traffic (likely Russia/China, ~20k views/day) ran per-page charges to roughly $1,200 in a few days; open to pre-rendering again only if it makes a meaningful difference without that kind of cost danger
- [stated] (30 Oct 2026) Upgraded printpeppermint.com's Cloudflare to the Pro plan and added a new default payment card so Claude can make future Cloudflare changes; wants bots blocked so usage statistics are accurate
