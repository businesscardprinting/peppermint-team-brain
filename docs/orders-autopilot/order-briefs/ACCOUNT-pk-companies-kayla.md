# Account brief: PK Companies · Kayla Dunnahoo (standing, all PK orders)

Written 2026-10-06 15:40 UTC by the Business Accounts chat (Cowork, Austin). This is an **account** brief, not a one-order brief: it applies to every PK order until the Business Accounts portal replaces this flow. Don't delete it when one order ships.

**Austin, 2026-10-06:** "She just placed an order, you have my approval to go ahead and kick off those order agents to begin doing the proofing and preparing the print-ready file." PK is the beta account for the new corporate portal (Kayla has agreed to be the beta tester). The goal is to take the designer out of this repetitive work.

## Who
- Kayla Dunnahoo, `kdunnahoo@pksti.com`, team **PK Marketing** (`teams.id f7a44ff4-8a01-4cce-8975-c6197d7250e3`). She's a long-time customer, ordering since 2022 across two profiles (410+ orders).
- She orders new-hire / replacement cards for PK employees. **One order = one employee**: `orders.project_name` is the employee's name.
- Jocelyn may be copied on account emails. Keep Kayla as the proof approver.

## The job (same every time)
- Soft Touch Business Cards, 3.5 × 2 in, **250 per person** (say "250 cards for <Name>", never a bare quantity total). Kayla designs the card herself in InDesign and uploads a 2-page PDF.
- **Known file traits** (from PP-2026-0721): the PDF has 1/8 in bleed and a TrimBox, with Roboto embedded. Colours are **Pantone spots** (433 / 430 / 355 / 1585 / 1795 C) plus some RGB. For this product, convert to CMYK and outline type for the print file. Proof from the converted file so she sees what prints.
- **File gotcha (run 87):** her InDesign PDFs are linearized with object streams. Rewrite with `qpdf --object-streams=disable --decode-level=generalized` BEFORE the `gs -dNoOutputFonts` CMYK step, or gs 10.02 silently drops back-page content. Always render-diff the print file against her PDF.
- The back carries a **services line** ("Inspection | Coatings … Safety & Rescue"). Her original template set it at 7 pt, about 1 mm from trim. **Standing rule (see Decisions): print whatever her latest file has; the 6.3 pt version (Roy, 0772) clears the cut by ~5.5 mm.** Don't ask about it again; at most a one-line production note if a new file is tighter than ~1 mm.
- **QR code:** scan it on every card. It should resolve to the person's linko page. If it doesn't scan, or it points at a different person, flag it in the proof message.
- **She re-uploads to answer.** A new file on the order after a proof = her change request. Diff it against the last source, build the next proof from it, and say what changed.

## How to run it
1. **Speed is the product.** Target: proof v1 within 60 minutes of upload, during any run. Her orders are paid at checkout.
2. **Pressman check:** the name in the file must match `project_name` letter for letter (front and back). The phone, email and QR must belong to the same person. Watch for a mismatched back on multi-person orders: it has happened before ("the proof shows Chad Cassia as both backs").
3. **No "Our take", no Peppermint Pause upsell.** This is template-locked corporate work (standing overrides: skip variants on reorders and brand-locked art). The only advice allowed is production safety (trim, QR, colour shift).
4. **Ship-to:** if the order or her messages carry an address for the employee, use it and repeat it back in the proof message ("shipping to Roy at …"). If none, ask once, in the proof message, never in a separate message.
5. On approval: build the print-ready package immediately (`📦 PR package vNN ready:` until `order.publish_print_package` is live) and hand off to the vendor in the same run. No Francis gate (standing override 2026-10-06 ~01:05). **Route: 4OVER (Internal)** (vendor `f040917b-ffe2-4fb0-964e-44bae32ada5f`), keyed in by hand by Francis: assignment row + `sync_vendor_assignment_header` + an internal note with click-steps (4over Business Cards 3.5 × 2, Soft Touch laminated both sides, 4/4, square, 250, ship to the order ship-to) and a deadline. Worked example: PP-2026-0721, run 86 (assignment f1963644).
6. **Template capture (new, for the portal build):** on each PK order, post one internal note:
   `🧾 PK template capture: name=… · title=… · phone=… · mobile=… · email=… · qr=… · ship_to=… · fields_changed_vs_last=[…]`
   These notes seed the people directory and tell us exactly which fields vary on her card. Internal only.
7. Voice: short, warm, Austin. She's busy and orders often, so no long explanations. Sign "-Austin" plus the usual AI line.

## Decisions log (append; newest last)
- 2026-10-06: Austin approves agent proofing and print-ready for all PK orders.
- 2026-10-06 18:00 UTC (PP-2026-0721, Ernest Flores): proof v2 asked "shrink the services line ~10%, or print as is?"; Kayla approved v2 by button without asking for the shrink → printed as designed.
- 2026-10-06 18:32 UTC (PP-2026-0772, Roy Larzo): Kayla uploaded a revised file with the services line at 90% (6.3 pt) → proof v2 built from it (run 87, 19:5x UTC). **Supersedes the line above for future cards: follow her latest file; the smaller line is her current template.** Asked once whether Ernest (0721, approved, not yet keyed) should match; answer by Wed 7 Oct 14:00 UTC, otherwise 0721 prints as approved.

## Owner and hand-offs
- **Orders Autopilot** owns every PK order thread (one voice).
- The Business Accounts chat owns the portal build and the beta invite. It does **not** message Kayla on order threads; the invite goes as its own message after Austin's go. Status: `claude/business-accounts/00-status.md`.
