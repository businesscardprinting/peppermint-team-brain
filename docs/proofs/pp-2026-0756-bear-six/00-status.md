# PP-2026-0756 · Bear Six Motor Co. (Mac McKellar) · status

Paid 2026-10-04 03:57 UTC, $1,180. Order: 32pt natural white cotton, duplex. Letterpress charcoal plus matte gold foil 171M with a registered deboss. One shared front and 2 backs: 500 Mac McKellar (Founder), 250 Mark Brede (Technician). Quote: QR-2026-1286.

## Proof v1: POSTED 2026-10-04 ~04:52 UTC
- Austin-directed in Cowork.
- Ops Bus records: cmd `12920423`, proof `42fa7691`, msg `df794660`, emailed.
- Internal notes and masters: cmd `577b6cf3`. The thread hold was released afterwards.

### What we found in his files
- Not vector. The front was a 3600 px raster with grey halo edges.
- The backs had live DejaVu text plus a raster B6.

### Rebuild: local vector engine
Build scripts: `build-scripts-v1.md` in this folder.
- **B6:** corner-preserving trace. IoU 0.99 against his foil mask.
- **Wordmark:** traced, with polygon snapping and unified baselines.
- **Font match:** 34 geometric sans tried, none matched, so it stays his letterforms.
- **Back type:** glyph outlines placed at his exact character positions.
- **Recraft vectorize:** tried on the wordmark. It reproduced the halo grime, so it wasn't used.

### Changes shown to him side by side
- Front lockup scaled evenly to 94% and centred. The B6 had touched the top trim.
- Gold rules set to 0.6 mm.
- Tagline: 5.25 → 7 pt.
- Letterpress contacts: 7.1 → 8 pt. Website: 6.6 → 8 pt.
- Inks listed: PANTONE 433 U (charcoal), matte gold foil 171M.

### Pressman
- First pass: FAIL. The lockup sat on the safe line, and the message wording was off.
- Both fixed, then PASS.

## Branding swap: Austin, 2026-10-04 ~05:20 UTC ("every proof carries our real logo")
Swapped silently: same v1, no resend, no email.

- **Done:** v1 rebuilt with `claude/brand/pp_brand.py` (real logo header + footer; card art unchanged). The thread attachment on msg `df794660` now points to the branded PDF.
- **Pending:** the proofs-bucket JPG behind proof `42fa7691`.
  - It needs Lovable PROOF-SWAP-1 (`proof.replace_file`, sent ~05:32 UTC, build only) plus Austin's publish.
  - An inbox note (`e712c4bf`) tells the Orders Autopilot to run it, then skip if he has already approved or a v2 exists.
  - Branded file: `messages/order-34178daf…/agent-1791091889111-PP-2026-0756_proof_v1.jpg`, sha256 `2a7364bf…`.

## Source-file upsell
- Offered his vector logo source files (B6 + lockup, colour + black, SVG/PDF/EPS) at **$245**, optional, as a post-payment premium per `claude/policies/source-files-policy.md`. If he declines, we keep them on file for his reorders.
- If he says yes: `order.amend` +$245, then send the pack with a branded cover sheet.
- The colour lockup SVG is saved here; the masters and the lockup PDF are on the order as an internal note.

## Portal check
View-as walkthrough of his portal: `claude/portals/01-view-as-walkthrough-2026-10-04-pp0756.md`.

## Next
- Approval loop: Orders Autopilot.
- After approval, two steps:
  - charcoal + gold drawdown photos on his cotton (promised)
  - draft package: combination die, with a foil-stamp bite on the fine type (tagline, titles) and a sculpted deboss on the B6 and rules
