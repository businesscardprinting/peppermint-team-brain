# Laser-cut file standard + audit of PP-2026-0643 / 0675 / 0676 (2026-09-28)

Trigger: Hank (WhatsApp, 28 Sep): "explain to your designer the file production of LaserCut… files for all three orders are not working" — PP643, 676, 675.

## Audit findings (production folders on Drive, checked file by file)

**PP-2026-0675 Velvet Copa / PP-2026-0676 The Lit Band** (duplex, 32pt soft-touch black: laser-cut window logo on top ply, foil on bottom ply)
1. Cut line = 0.25pt stroke in rich black (same colour as foil art) — no dedicated cut colour/spot/layer.
2. File doesn't state window vs stencil → Hank read it as stencil and asked for bridges; client (Don) intended windows (islands drop out, counters reappear as foil knockouts on layer 2).
3. Counter paths cut inside window letters — redundant; cut outer contours only.
4. Foil layer 2 outline identical to cut → zero tolerance; spread foil +0.5 mm.
5. 0676 script counters in foil layer are slivers <0.5 mm → foil reverse fills in (house min 0.6 mm).
Artboards 252×144pt consistent across layers (good).

**PP-2026-0643 JM Medical Billing** (48pt triplex white/red/white; red elements = laser reveal of core)
1. PRF folder contains only CMYK PDFs — NO laser/engrave file supplied. Red icons + heartbeat printed in CMYK red.
2. Heartbeat strokes 0.35–0.5pt (0.12–0.18 mm) — far below reveal minimum; thicken to ≥0.5 mm (client already OK'd thicker) and outline to fills.
3. Icons need vector fills, lines ≥0.5 mm, gaps ≥0.4 mm (globe previously flagged as raster).
4. Knock reveal elements out of CMYK; front red cross stays PRINT-ONLY per client (18 Sep).
5. Approved proof PDF carries another client's doc title (QR-2026-0893 Queen City Elite Paw Spa) and leftover text "ty@tyminchin.com" in laser panel — template hygiene.

## House standard (proposed, confirm with Hank)
- One operation per file, same artboard. Spots: CUT 100M (0.25pt stroke, overprint), KISS C60M100, CREASE C100, PERF C100M60 (solid + cut/tie in README), ENGRAVE M60Y100 (fills only), REF-NOPRINT K30.
- Minimums (250–350gsm): bridge 1.0 mm (1.2–1.5 handled), slot 0.8, gap 1.0, edge frame 3, reveal line 0.5/gap 0.4, foil knockout 0.6 after spread, crease-crease 6.
- Multi-layer: ±0.5 mm tolerance → spread 0.5 mm, critical print 2 mm from cuts.
- Every cut file ships with keep/waste preview + README intent line.
- New file tokens: `laser-engrave` (not in parser vocabulary yet — add), `diecut` for laser cuts.
- Open questions for Hank: colour mapping (100M vs RGB red/DXF), face-down/mirroring, laser-to-print registration method, lamination tolerance, reveal knockout vs underlay.

## Deliverables
- Training PDF: peppermint-laser-cut-file-guide-2026-09-28-v1.pdf (10 pp, pages 2–3 order fixes).
- Public guide: content_articles slug `laser-cut-file-setup-guide`, cluster die-cut, id 5beeb5cb-11cd-48bd-9b7a-07edd59a45b9, inserted as DRAFT. URL when published: /guides/die-cut/laser-cut-file-setup-guide
- SEO caveat found: DB guides render client-side only (no loader/prerender) and no sitemap includes content_articles — needs a Lovable fix for any DB guide to rank.
