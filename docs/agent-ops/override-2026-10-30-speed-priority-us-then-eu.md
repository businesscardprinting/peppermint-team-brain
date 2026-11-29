# Override · 30 Oct 2026 · Speed is the top usability priority; North America first (US), then the EU

Source: Austin, 30 Oct 2026 (Cowork, reorder-guard chat). Applies to the Speed Team (`claude/speed-team/`), SPEED-* Lovable prompts, caching and edge decisions, and how weekly measurements are run. Fold into standing-overrides at the next board run.

Austin, verbatim:
- "The speed optimizations we do should be focused on North America, primarily the United States, and then the European Union as a second priority."
- On the Lovable Cloud database being in Ireland: "I kind of regret doing that, so I'm not sure if it makes sense to switch. I'm not sure if it would make that much of a speed increase anyway."
- "I really want speed as a top priority. To be honest, it's the highest priority for usability… I'm happy to [pay for premium Cloudflare] because it's a worthwhile investment."
- On pre-rendering: happy to invest "if it will make a noticeable, meaningful difference", but not with runaway per-page costs. He cancelled Prerender.io after bot traffic (~20k views/day, likely Russia/China) ran up roughly $1,200 in a few days.

## Rules
1. **Speed is the top usability priority** for the storefront, on phones and desktops. Speed fixes outrank cosmetic work in the morning dev queue.
2. **Measure from the US first.** Every weekly speed run reports US numbers as the headline (US East + US West where possible), with EU second. A change that helps the EU but hurts the US doesn't ship.
3. **Pick fixes by US visitor impact:** edge caching of public HTML (served from the US edge with no database trip), server bundle and render time, image/video weight, and fewer sequential database calls per page.
4. **Paid tools are welcome when measured.** Propose a paid Cloudflare plan or add-on with a before/after measurement and a monthly cost cap. Never usage-billed per page or per render without a hard cap. No more Prerender.io-style uncapped per-render billing; bot floods must hit the cache or be blocked, never a metered service.
5. **Database region (Ireland) is NOT being moved now.**
   - Evidence (26 Oct weekly): from a US egress, a Supabase REST call answered in about 0.16 s, while HTML TTFB was 3–6 s with every page uncached (`cf-cache-status: DYNAMIC`). The region costs roughly 0.1 s per sequential database round trip; the seconds come from uncached, slow server rendering.
   - Revisit after edge caching (PERF-3c) and SPEED-1/2 are live. Then count the sequential DB calls per page render. If a typical US page still spends more than ~0.5 s waiting on the database, propose the move. It would be part of a larger hosting decision; see `claude/command-center/inbox/2026-10-30-leave-lovable-scorecard-idea.md`.
6. The team's admin work (Philippines, Lisbon, Berlin) must not get noticeably slower as a side effect of any US-first change.
