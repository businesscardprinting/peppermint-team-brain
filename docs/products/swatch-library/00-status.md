# Peppermint Swatch Library: Foil Card Ed. 02 + Pairings Vol. 01 (status 10 Oct 2026, video chat)

**Ask (Austin, 8 Oct):** vector mockups of the V2 hot foil swatch card and the Colorplan paper × foil set, hyper-real NB Pro renders of both sides and of every pairing (single and grouped), good enough to presell. Plus names and a naming convention.

## Shipped
- **Vector flats (art-director engine, outlined type, real logo SVG):**
  - The Foil Card · Edition 02: 5×7 in, front Pristine White (25 foils, 5×5), back Ebony (8 best sellers in white P92 + fine-detail strip in 171M + QR to /foil?utm_campaign=fc02). One plate SVG per foil (25).
  - Pairings · Vol. 01: 24 cards at 3.5×2 in (`pairs.json` is the source of truth), one foil plate per card, coral belly band.
- **Preflight (House Spec v2):** P92, 171M, L2-004 and 101 plates pass with warnings. The only FLAG is the intentional 0.10 mm line in the fine-detail strip.
- **Renders (NB Pro, AI):**
  - All 24 single pairings passed text QC with zero fixes.
  - Group shots: banded stack (clean), fan (no text), flat lay of all 24, and a kit shot (Foil Card + Pairings deck).
  - Foil Card: front hero, front stack, front macro (clean as rendered) and back hero.
- **Text-fix compositor:** NB garbles small text, so every label, code, logo, QR and subtitle on the Foil Card and flat lay was replaced from the vector flats. Swatch centres → thin-plate-spline warp; paper shade comes from the render; the render's own foil swatches are kept. The back QR decodes from the final render. Code: `tools/` next to this file (`fcwarp.py`, `local.py`, `flatlay2.py`).
- **Dropped:**
  - fc2 (both-sides shot): back too wrong to patch cleanly.
  - fc4 (detail macro): wrong foil bar, broken lines.
- **Delivered:**
  - Chat: hero board plus 4 pairing sheets.
  - Austin's Mac: `Desktop/AI EXPERIMENTS/video reshoot/Swatch Library presale/` (renders, sheets, vectors+plates+preflight zip).


## 10 Oct: spec v2 + RFQ to Hank (SENT)
**Austin's decisions (10 Oct):**
- Foil Card = duplex: front BRIGHT-WHITE cotton (not natural); back black uncoated (bright-white uncoated front OK if cotton isn't stable). Front offset 2 PMS: Black 6 U + coral (PMS 178 U used, logo mark only). Back all foil, White P92 for text; reverse-out option (white sheet + offset black back) also priced. Edges: hot foil, not painted (our pick 101 yellow gold; holo L2-004 priced as alt).
- Pairings = the ENTIRE current Colorplan range, one pairing per colour (50 cards), foil both sides, back carries paper name + weights, foil name + code, fine-line test. Price loose + belly band vs drilled corner + metal post (fan book), and the difference.
- Likes the tall editorial title face (it's Libre Caslon Display, not Instrument Serif); type may still change; wants a more ownable type series later.
- Hank must get price + artwork approval from us before production.

**Built (art-director engine, v2):** `tools/v2/` here (build_fc2, build_pd2, pack_*, sheet_*; `pairs50.json` = source of truth for the 50 pairings, 34 distinct foils).
- Foil Card plates: 2 ink (Black 6 U, PMS 178 U) + 25 front foils + 8 back foils. Black plate title weighted up 0.035 mm/side to clear the 0.10 mm offset floor; preflight PASS WITH WARNINGS on ink + foil plates.
- Print-ready PDFs with crop marks, one plate per page: PP-SW-FC-02_print-ready_v01.pdf (38 pp), PP-SW-PR-01_print-ready_v01.pdf (104 pp incl. die/hole page and band).
- 3 bilingual (EN/ZH) 2D proof + build sheets.

**RFQ PP-SW-2026-10 sent 10 Oct ~04:40 UTC** to Hank (45948664@qq.com), cc Francis, Gmail thread `1a124195f436e8a6`, 9 attachments verified (3 sheets, 4 renders, 2 PDFs). Tiers: Foil Card 250/500/1k/2k (options A/B/C, edge 101 vs L2-004); Pairings 100/250/500/1k sets (band vs drilled post). Asked: unit prices, setup/plates/dies separate, production days, DHL cost + weight to our US address, sample set cost, file suggestions. Reply asked by Wed 14 Oct. No vendor/customer firewall issues (vendor-facing, no customer info).
- Renders attached are preliminary (still show coral painted edges and 24 cards); email says spec + PDFs win.

**Next:** watch the thread (reply-all, keep Francis); log prices; Austin approves price + final art (money gate) before Hank produces. Then re-render presale images to the v2 spec (black back, foil edges, 50 cards).

## Naming (proposed; Austin to pick)
- **Family:** Peppermint Swatch Library.
- **Products:**
  - **The Foil Card · Edition 02.** Web subtitle: "Hot foil swatch card · 25 foils".
  - **Pairings · Vol. 01.** Web subtitle: "50 coloured papers × 50 hot foils" (v2: 50 cards).
- **Numbering:** editions for cards, volumes for decks. Each card in a deck is "Pairing NN · Paper × Foil Name Code".
- **Foil label format:** `NAME · code · BEHAVIOUR`.
- **SKUs:** PP-SW-FC-02 and PP-SW-PR-01.
- **Rules:** "Colorplan" appears in descriptions only, never in product names. Avoid "Index" (Foilco's name).
- **Alternates:**
  - Foil card: Foil Field Guide.
  - Deck: Paper & Foil Pairings, Foil on Colour.
- **To confirm:** working names Satin Gold 177M and Antique Gold 176-2M. Spelling "coloured" vs "colored" for the US.

## Pending (Austin-only)
- Pick the names.
- Presale price, ship window and run size. This is a pricing rule, so Austin only.
- Go/no-go on using the renders on the site and IG.
- **Disclosure if used:** label the images "AI-rendered preview. Final product photographed on arrival."

## Next
1. Once names and price are picked: presale product pages (Lovable prompt), an IG carousel (flat lay → kit → 4 singles), and a vendor RFQ with the plates. Every RFQ carries a visual.
2. After samples exist: reshoot real photos and replace the AI renders. Replace the approximated Antique Gold 176-2M and Clear Gloss.
