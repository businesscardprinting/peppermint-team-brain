---
name: pp-quoting-workflow
description: Print Peppermint client quoting workflow — per-job output format, locked pricing methodology, production auto-flag rules, vendors, and session history (V3 → V4)
sources: [backfill, chat]
aliases: [Print Peppermint, quoting, MASTER QUOTING]
---

## Session
- [stated] Runs numbered "MASTER QUOTING" chat sessions; V4 started 2026-07-22 with a full carry-over block from V3 (~40 jobs quoted in V3 across paper, metal, wood, plastic/NFC, wedding suites, stickers, brochures, hang tags, gift cards, place cards, stationery)

## Per-job output order
- [stated] 1) production read (terse, pressman-direct, flag landmines) 2) tiered pricing table w/ per-card + directional-vs-[[hank]]-confirmed noted 3) minified admin-import JSON 4) very short client reply
- [stated] Then offers Hank confirm spec / Higgsfield prompt as next steps when relevant

## Pricing (locked)
- [stated] Landed = (production + shipping + $30 fixed) × markup; the $30 is folded in BEFORE markup, never dropped
- [stated] Markup: 2.5× standard (60% GM), 2.0× win-the-deal/strategic/volume/trade, 3.0×+ value/wedding/luxury
- [stated] Heavy items (pocket folders, metal, large format, tents, high-volume flat, boxes, prayer cards) = (production × markup) + freight passthrough at cost; freight never marked up
- [stated] Pocket folder reference (9×12 Colorplan-equiv, blind emboss): 250=$420+$220 ship, 500=$540+$440 ship, 750=$650+$660 ship
- [stated] Own specialty estimates run 2–3× hot — treat as directional ceilings pending Hank
- [stated] Benchmark file studio-benchmark-pricing.md = 427 Hank quotes + 598 orders; 2nd foil color = 2× foil delta, duplex = $45 flat once
- [stated] Multi-name/multi-set: price per design × N, no volume break from pooling (distinct plates); shared setup amortizes, never stacked × N; combined-set total on qty field, breakdown in descriptor
- [stated] Design services $150–950 by scope, creditable to order; metal single-card orders $250 minimum, $25 fixed on heavy metal shipping

## Production auto-flags
- [stated] Deboss/emboss won't seat on soft-touch or silk lam (needs uncoated/cotton); spot UV needs coated/lam, clear foil is the uncoated substitute
- [stated] QR codes print only, dark modules on light ground — never foil/UV/emboss
- [stated] Foil min stroke ~0.6mm/1pt; two foils can sit adjacent but not overlap/stack
- [stated] Foil/gilt edges require square corners; painted edges tolerate rounded
- [stated] Emboss/deboss both sides on single-ply telegraphs → duplex
- [stated] AI renders showing gradient/3D/glowing/chrome-bevel foil get reset to flat solid foil
- [stated] 5×7+ exceeds standard die = oversize custom; NFC — metal blocks the chip (plastic back), per-person unique URLs = variable encoding add

## V3 rule updates carried into V4
- [stated] Internal steer, never disclosed to clients: move clients from Scodix/digital raised foil and raised UV toward hot foil + emboss/deboss builds where design and stock allow; where impression won't seat, offer stock flip to uncoated/cotton as recommended and soft-touch/Scodix as fallback
- [stated] No opaque ink passes on specialty card work (no white/gold-tone/screen ink) — use hot foil with pigment foils instead; house palette or custom pigment foil rolls at $50/color
- [stated] Hard copy/printed press proofs not offered by default; if a client insists, $250 minimum, credited to order
- [stated] Client reply tone: extremely short, direct, authoritative bordering on arrogant — no warmth, no enthusiasm, no pricing echo (quote link carries it), one production note max, booking link, signed third-person "Austin / Print Peppermint"

## Data sources / tooling
- [stated] Site and database run on Lovable; wants quoting sessions wired to live product info, customer profiles and order history rather than re-pasted context
- [stated] Has a team he wants working in Claude alongside him (evaluating shared accounts vs. individual ones, and how to control his custom skills across them)

## Honesty rules
- [stated] Never invent live facts — stock availability goes to Hank, FX rates get searched, Berlin does not produce (Hank/China + 4over/US)
- [stated] Search past chats for prior client/quote consistency; reconcile was→now when Hank's real costs land

## Vendors / stock
- [stated] [[hank]] (China, custom specialty), 4over (US Quick Ship/Akuafoil), Navitor (US envelopes), CLF/Minghe (metal/composite), CHENHUI (primary foil supplier); Colorplan/Fedrigoni Materica/Gmund/cotton stocks
- [stated] WhatsApp is Print Peppermint's main channel with vendors and team (possibly clients too); wants a convenient way for Claude to use it. Text/SMS (Google Voice) seen as the universal client channel
- [stated] Sample packs: comped sample pack orders go through the normal workflow to Handy Bindery, where Nicole fulfills them and posts tracking on the order
- [stated] Handy Bindery should always have customer and shipping info for orders headed to them (e.g. from Asia vendors) before the boxes arrive, regardless of order status; wants every stage of order processing kept moving with no chasing
- [stated] Handy Bindery (US) receives orders from production vendors (e.g. Hank/Asia) for fulfillment; policy: Handy should always have the customer and shipping info for orders headed to them, ideally before arrival, regardless of order status
