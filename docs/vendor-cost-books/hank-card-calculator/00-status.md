# Hank card cost calculator: 00-status

Updated Mon 23 Nov 2026 (Austin chat). INTERNAL ONLY: vendor, costs and freight never go customer-facing.

## Versions
- v1 (Oct 2026): `HANK - Quotation Calculator.html`. Tested 14 Oct against 181 real Hank invoices: +22% over invoices overall (letterpress +43%, foil + emboss +27%, multi-name +52%, foil-only about −2%). Not embedded. Austin leaned toward keeping cost-book estimates. SQL port: `claude/pricing/hank_calc_core.sql` (v1 tables).
- v2 (23 Nov 2026): `Business_card_quote_tool11-23.html`, reviewed today.

## v1 → v2 changes
- Base table rebuilt. 48pt now has its own price per stock (v1 was 16 + 32 − $10 + forced $45 duplex). Import Premium Paper removed. New Uncoated series. Black/Colored 16pt $5 placeholder fixed.
- Most add-ons cheaper: foil/emboss/deboss hit, letterpress, edge, die-cut, rounded, flat UV ($110 → $80), spot colour ($80 → $74). Raised UV is dearer at 1,000+.
- New items: Hole, Fake letterpress (deboss), Single-sided emboss (+$45 per 1,000 batch fee, forces duplex). Count boxes (1–9) on foil, emboss, LP, spot colour.
- Thermo banned on Silk; raised and flat UV Silk-only. Spot colour no longer Silk-only.
- Multi-style discount (20% at 10+, 30% at 20+) removed: styles are now simply multiplied.
- Freight: $15 for the first kg, then $12/kg once it's 2 kg or more (label still says $15/kg). Matches our 28 Oct DHL planning rate.
- Fixed from our 10 Oct list: duplex at 5,000, silk 16pt 100 vs 250, black/colored $5, style-discount cliffs. Answered: silk includes soft touch/matte lam; two-material duplex = uncoated price + Duplex.
- Net effect on common builds (production + freight): foil and letterpress builds −8% to −17%; 48pt builds −25% to −31%; black stock +14% to +16%.

## v2 bugs / open
- Plate and special-foil extras are multiplied by Total Styles (double counts).
- Styles field still disagrees with note 2. Example: 3 names × 250 cotton 32pt foil = $240 by Styles vs about $211 by total-qty tier.
- Raised UV 1 + 2 sides (and thermo 1 + 2) can still both be ticked.
- Freight still assumes 3.5×2 at any size; note 1 wording on sizes is unclear.
- Still unanswered: DDP/duties, foil + registered deboss as one or two hits, what "special foil" covers, price validity.

## Decision pending (Austin)
Options: (A) primary cost source, (B) incorporate as a second opinion, gap filler, invoice audit and team training tool, with the cost book staying primary, (C) ignore.
Claude's pick: B, gated on a read-only v2 backtest against about 370 Hank invoices in `cost_observations`. No build, no pricing change, no standing override until Austin decides.
