# CTA-FOOTER-1 · Footer "Open the Studio" breaks onto two lines

**Status:** drafted 29 Oct ~18:10 UTC (Cowork, Austin chat "Another small patch for tomorrow morning's dev run"). Queued as job 4 on the Fri 30 Oct 06:17 UTC morning timer `trig_01Dbfp2cfoRyTJU4FmjayCwQ`, after CTA-DARK-1. Customer-facing UI, so morning window only. Owner lane: `claude/storefront/cta-system/00-status.md`.

## Diagnosis (Cowork, read from source at HEAD on 29 Oct)
Austin's screenshot: the footer CTA band (shown on every page). "Open the Studio" (`AiButton`) has the label on line 1 and a bare arrow on line 2, so the pill is twice the normal height.
- `src/components/layout/Footer.tsx` ~L144: `<AiButton asChild><Link to="/studio">Open the Studio <svg …arrow…/></Link></AiButton>`. The hand-drawn arrow SVG came from the pre-CTA-SYSTEM-1 footer button and was carried over during the migration.
- `PrimaryAction` puts all of the child's children into `<span class="primary-action-label">`. Tailwind preflight sets `svg { display: block }`, so the arrow forces a line break inside the label.
- **The arrow shouldn't be there at all (Austin asked).** Under the CTA rules (override-2026-10-24-cta-system), `ai` = sparkle + agent ring with no arrow, `go` = arrow chip, and `buy` = price + arrow. The component draws its own icons, so call sites pass text only.
- The same leftover pattern exists elsewhere: `DesignServicePage.tsx` "Start in the Studio →" (text arrow on an `ai`), and `PublicQuote.tsx` ~L1462 `GoButton` with a `CalendarDays` icon inside the label (this will wrap the same way). Several multi-line `<Link>` call sites weren't visible in the migration report and need checking.
- Side note: the "Request a Custom Quote" link next to it is a hand-rolled `rounded-md` link, not the system's secondary outline button, so the pair doesn't match in radius or height.

## Prompt (send as is)
# CTA-FOOTER-1

We are inside the 06:00–12:00 UTC window. BUILD only, do not publish. Front-end markup, styles and tests only: no migration, no AI, no cron. Read root AGENTS.md (buy / go / ai rules) and `src/components/ui/primary-action.tsx` + its contract tests first. CTA-DARK-1 may have just changed the same files. Build on top of it and don't undo it.

**Why (Austin, 29 Oct, with a screenshot of the footer CTA band, dark theme, desktop):** the footer's "Open the Studio" button spills onto two lines. The label is on line 1 and a lone arrow is on line 2. The footer is on every page, so this is the most-seen button on the site.

**Cause (confirmed in source):** `src/components/layout/Footer.tsx` passes `Open the Studio` plus a leftover inline arrow `<svg>` as the Link's children. `PrimaryAction` wraps all of that in `.primary-action-label`, and preflight's `svg { display:block }` pushes the arrow onto its own line. The `ai` kind never has an arrow (sparkle + ring only), so the arrow is leftover markup, not a missing style.

1. **Footer:** remove the arrow SVG. The call site becomes `<AiButton asChild><Link to="/studio">Open the Studio</Link></AiButton>`. Result: one line, sparkle on the left, same height as every other `ai` button.
2. **Same leftover everywhere:** search every `BuyButton` / `GoButton` / `AiButton` call site (including the multi-line `<Link …>` / `<a …>` children in VisualizerCTA, SoftTouchClassicProduct, CaseStudyDetail, FoilDesignIdeasGuide, IgLinkPage, HowItWorks, ClassicPaperPage, FamilyHub, SubstrateDetailPage) for icons, SVGs, `→` / `›` / `->` glyphs or arrow components inside the label. Remove them. Known cases: `DesignServicePage.tsx` "Start in the Studio →" → "Start in the Studio"; `PublicQuote.tsx` `GoButton` "Book a call" with `CalendarDays` → text only (the go chip is the icon). Labels and links otherwise stay as they are.
3. **Make it impossible to repeat:**
   - In `primary-action.tsx` / its CSS: `.primary-action-content` is a single-row inline-flex (no wrap, items centred, gap unchanged) and `.primary-action-label` is `min-w-0`, so an icon or chip can never drop onto its own line. If a label is genuinely too long for its container at 360 px, the text may wrap inside the label, but the spark / chip / price stay on the row.
   - In dev builds, `PrimaryAction` warns in the console if the label content contains an element (svg / img / icon component) rather than text.
   - Button contract test: render each kind with an svg child and assert it fails the "text-only label" rule; plus a guard test that scans `src/**/*.tsx` for `<(Buy|Go|Ai)Button` children containing `<svg`, a lucide icon, or a trailing `→` and fails the build if it finds any.
4. **Match the pair in the footer:** replace the hand-rolled "Request a Custom Quote" `<Link className="… rounded-md border …">` with the system's secondary outline button (`Button asChild variant="outline" size="lg"`), so its height and radius match the `ai` button next to it. Copy and target are unchanged.
5. **Check, in light and dark theme:** the footer band at 1440, 768, 390 and 360 on `/` and one product page (`/business-cards/dual-raised`); plus `/design/*` (one design service page) and one customer quote page with the "Book a call" go button. Every primary action must be a single row with no orphaned icon. Put before/after screenshots of the footer in the reply.

**Do NOT change:** the `ai` / `go` / `buy` visuals, the coral token, sizes, the label wording (other than removing arrow glyphs), link targets, analytics handlers, or the header "Open Studio" button. No arrow gets added to `ai`.

**Reply with:** the cause you confirmed, every call site you cleaned (file:line, before → after), files changed, footer screenshots before/after (light + dark, 1440 + 390), tests. Run the full build and fix until it passes.
