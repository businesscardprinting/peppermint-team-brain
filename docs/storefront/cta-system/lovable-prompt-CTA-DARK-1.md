# CTA-DARK-1 · The `go` button disappears in dark mode

**Status:** drafted 29 Oct ~17:45 UTC (Cowork, Austin chat "Lovable found these two issues"). Queued for the Fri 30 Oct morning window by timer (customer-facing CSS, so window only). Owner lane: `claude/storefront/cta-system/00-status.md`.

## Diagnosis (Cowork, from Austin's screenshot + `src/components/ui/primary-action.tsx` / `button.tsx`)
Austin's screenshot: `/business-cards/custom-embossed-debossed`, desktop ~1440, dark theme. "Configure & price" (`GoButton`, variant `go` → `.primary-action-go`) shows only its label and the coral arrow chip. The pill itself is ink-filled with no border, and in dark mode ink is the page background, so the button has no visible shape. The header's "Open Studio" (light outline) reads fine.
Austin: "I think there should be some kind of white background or outline to show the full rectangle surface area, like there is in light mode."
**Pick (Cowork):** invert it in dark: paper fill, ink label, coral chip, the mirror of the light-mode ink-on-paper pill. It's the strongest affordance and keeps coral fill reserved for `buy`.

## Prompt (send as is)
# CTA-DARK-1

We are inside the 06:00–12:00 UTC window. BUILD only, do not publish. Front-end styles and tests only: no migration, no AI, no cron. Read root AGENTS.md (buy / go / ai rules) and the button contract tests first.

**Why (Austin, 29 Oct, with a screenshot of `/business-cards/custom-embossed-debossed` in dark mode at desktop width):** the "Configure & price" `go` button shows only its label and the coral arrow chip. The ink pill fill is the same colour as the dark page, so you can't see the button's shape. In light mode the ink pill on paper reads clearly. Austin: "there should be some kind of white background or outline to show the full rectangle surface area, like there is in light mode."

1. Confirm the cause in the styles for `.primary-action-go` and the dark-theme tokens (the go fill = ink token ≈ dark background, no border).
2. **Dark theme, and any dark surface in light theme** (e.g. `surface-plinth`, the phone sticky bar, dark hero bands): `go` becomes the mirror of light mode. Paper / off-white fill (use the existing paper or background-inverse token, not a hard-coded #fff), ink label, coral chip with its ink arrow unchanged. Hover dims the fill slightly on fine pointers only; the press state works everywhere; the focus ring is visible on dark. Light mode on light surfaces stays exactly as it is.
3. **Audit `buy` and `ai` in dark theme too.** Each must show its full edge:
   - `buy`: the ink price segment has a visible boundary (check CTA-SYSTEM-1b's lifted segment and ring).
   - `ai`: the ink fill is edged by its ring, and with reduced motion the static ring still shows the edge.
   Cover disabled, loading and success states.
4. **Contrast rule in the button contract tests:** for each kind, in light and dark theme and on `surface-plinth`, either fill-vs-surroundings ≥ 3:1 or a border ≥ 3:1 (WCAG 1.4.11), and label ≥ 4.5:1. The tests fail if a kind can disappear into its background again.
5. Check in both themes: `/cta-preview` (Paper + Ink), `/business-cards/custom-embossed-debossed` and `/business-cards/dual-raised` at 1440 and 390 (phone sticky bar), and one customer quote pay page. Put the screenshots in the reply.

**Do NOT change:** the coral token, the light-mode look, button sizes, labels or layout, the one-buy-per-viewport rule. `go` never gets a coral fill.

**Reply with:** the cause you confirmed, files changed, before/after screenshots (dark + light), the contrast numbers per kind, tests. Run the full build and fix until it passes.
