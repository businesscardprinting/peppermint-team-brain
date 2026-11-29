# CTA system · 00-status

Owner: Cowork chat "primary CTA exploration" (24 Oct 2026). Hand any storefront button/CTA styling work here; don't start a parallel one.

## Decided (Austin, 24 Oct)
Rules: `claude/agent-ops/override-2026-10-24-cta-system.md`. Exploration canvas: https://claude.ai/artifact/FVAP6diUskDxFGxoAmtzux (10 treatments; chosen: 08 split ledger = buy, 10 arrow chip = go, 09 agent ring = AI).

## Shipped (built, NOT published: waiting on Austin's publish)
- **CTA-SYSTEM-1** `umsg_01m5q74k59fdmrjss0mg4kzaef`, sent ~15:05 UTC on Austin's one-time weekend override; done ~15:41, 14.3 credits, commit `f05331b9`. `BuyButton`/`GoButton`/`AiButton` in `src/components/ui/primary-action.tsx`, coral token → #FF584D, ~90 call sites migrated (repo report `docs/cta-system-1-report.md`), host-guarded `/cta-preview`, button contract tests in prebuild. Lovable reports a clean build, 19 unit tests and 31 browser checks at 5 viewports. The customer-portal quote pay flow was not exercised.
  - Interpretations: BuyNowFromCard is a quote request → `go`. Studio composer send button moved from coral to ink. Footer, trade space and holdover pages got an `ai` "Open the Studio".
  - Side effect: migration `0596` (Lovable mandatory security check) put RLS on `publish_queue_youtube_backup_20261024`, service role kept. Flagged to the YouTube lane.
- **CTA-SYSTEM-1b** `umsg_01m5q9kv41fxcb551bavnxbxwa`, done ~16:05 UTC, 2.1 credits, commit `068926c0`: dark-surface price segment lifted + ring, loading keeps full colour (test added), success check grouped with label, Studio handoff label "Order N cards".
- **Verified by Cowork** (local render of `068926c`, 16:15 UTC): all four 1b fixes visible on `/cta-preview` (Paper + Ink) and the phone sticky bar on Dual Raised at 390. Desktop and tablet Dual Raised were checked on `f05331b`.
- CHAT-DOCK-1 prompt updated to keep the new buttons and use a 48×48 docked chat button.

## Pending
- **Austin publishes.** After publish: check the live `/business-cards/dual-raised` at 390 and 1440, and one customer quote pay page.
- Dual Raised shows $300 at 250 (Austin's screenshot showed $290). This isn't from this job; the pricing lane should confirm it.
- Open for Austin: warm the logo swirl too (#FF4F5E → #FF584D)? Default if silent: logo unchanged.

## Next step
Post-publish live check (no timer set; whoever sees the publish first, or Austin asks here).
