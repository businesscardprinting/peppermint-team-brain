# Packaging substrate library (/substrate): status

Owner: Cowork chat (Austin, 10 Oct 2026: "polish and finish up this page, add some images, and add whatever other reference material you think is necessary"). Updated 10 Oct 06:12 UTC. **Done in preview; waiting on Austin's publish.**

## Shipped (preview, unpublished)
- **SUBSTRATE-POLISH-1** (`umsg_01m4hz4rw8ezabf2fwaycpbwwe`, done 04:52 UTC, commit `0fe4a697`, 11.7 Lovable credits, build green, 4 tests pass).
  - **26 Nano Banana Pro images** (Higgsfield, 2K): 14 entry heroes on the black plinth, 9 layer-stack cutaways on warm off-white (no baked-in text), hub hero 21:9, carton + pouch banners. Physics-checked; 7 regenerated. 34 generations = **68 Higgsfield credits** (budget 120). Rehosted (jpg + 1600 webp, share crops); `substrates.swatch_url` set on all 14 rows (that DB change is already live; old live pages don't show it).
  - **Copy** (house voice, firewall clean): best for, look and feel, printing on it, barrier, run sizes, after use, outside→inside layer lists; hub at-a-glance table (14 rows), "Pick what's inside first", "Carton laminate or folding carton?", "What a film can and can't take", "Claims, certified or not at all", 8 FAQs + FAQPage JSON-LD, CTA row. No prices.
  - **Head fix:** category and entry pages now own their titles/meta (they were showing the homepage head). Studio button stays `product=boxes` (Lovable tested `folding_carton`; it falls back to a generic brief).
- **Preview check 05:16 UTC (built-in browser):** hub, `/substrate/carton-laminates`, `/substrate/pouch-films/kraft-pet-alu-pe-pouch`, `/substrate/carton-laminates/aseptic-brick-laminate`: correct titles and meta, OG image set, every hero/stack image returns 200 and renders, layer lists render as text, 14-row table, FAQ schema present, no prices, no horizontal scroll at 320 px. Entry pages also picked up an existing "We've printed on this" link (Café de Enrico coffee pouch case study).
- **SUBSTRATE-POLISH-1b** (`umsg_01m4j3ys5dfc6bpvjan5n0x13j`, done 05:22 UTC, commit `cb11bf25`, 3.4 credits): 13 older strings rewritten without em dashes (summaries, structure lines, print methods, hub intro, table component cells); new test renders all 17 routes and finds no em dash; 5 substrate tests pass, build green. Lovable also saved "no em dashes in website copy" to its project memory.

## Judgement calls (Austin can overrule)
- **Cartons:** we can't print aseptic or gable-top cartons ourselves. Copy says we design the artwork and prepare files for the carton maker or co-packer, linking Packaging Artwork. No carton MOQs exist publicly, so none are quoted.
- Pouch run sizes reuse the coffee-bags numbers (digital ~500/design, gravure ~10k, below 500 = stock bag + label).
- "Custom coffee bags" kept out of titles (owned elsewhere per the cannibalisation registry).

## Pending
- **Austin:** publish (one publish carries POLISH-1 + 1b). Default if silent: stays in preview.
- Later: swap AI heroes for real photos when we hold samples; register heroes as Studio SWATCH_FLAT refs after a realism OK (inbox note `2026-10-10-substrate-library`).

## Research
Two Firecrawl subagents (~58 calls). Summary + sources in Drive: `packaging__substrate-library__research-2026-10-10.md` (id `1H-cp0tWrvSOt2HUFzVZYWPEKDFtfSmi5`). Pouch market/feasibility: `claude/packaging/coffee-bags/00-status.md`.

## Next step
None in this lane until Austin publishes. After publish: open live /substrate once to confirm images and titles.
