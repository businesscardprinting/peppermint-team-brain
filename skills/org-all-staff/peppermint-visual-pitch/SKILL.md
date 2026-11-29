---
name: peppermint-visual-pitch
description: End-to-end quote-to-pitch workflow for Print Peppermint. Use whenever a customer quote request (text + brand attachments) is pasted into Claude Design and Austin or staff need the full sales package - admin JSON quote, alternative card/print design concepts, high-res JPG exports, a branded one-page proof sheet, and a hyper-realistic AI mockup prompt. Triggers on "here is a quote request," "build the pitch for this," "quote and mockups for," pasted quote-form content (QR-numbered requests), or any request to turn a customer inquiry into a visual pitch. Complements peppermint-quote-builder (pricing math) and peppermint-creative-art-direction (spec strategy) - this skill orchestrates the deliverable set.
license: MIT
metadata:
  author: Print Peppermint
  version: 1.0.0
---

# Peppermint Visual Pitch

Turn a pasted customer quote request into the complete sales package in one session. The pitch philosophy: the client asked "is this possible?" — answer with a photograph of their finished product, not a price sheet.

## Required inputs (ask if missing)
- The full client request text (never summarized)
- Brand assets: logo(s), palette, any reference imagery
- Austin's target spec and price ("$X design + $Y production") — if absent, derive from peppermint-quote-builder methodology and confirm before finalizing

## Deliverable set (all five, every time)
1. **Admin JSON quote** — minified single line for the printpeppermint.com admin importer. Schema per peppermint-quote-builder: client, project, specs{size, material, front, back, variable_data, quantity, includes[], turnaround}, options[] with tiers[{qty, total, per_piece}]. Verify per_piece × qty = total. Design fee (flat, per_piece null) and production are separate options.
2. **Design concepts** — 3 alternative fronts + 3 alternative backs (or equivalent for non-card products) on one pan/zoom canvas, ids 1a–1f, each labeled. Standards:
   - Simulate techniques honestly: foil = metallic gradient with sheen, not flat color; emboss = shadowed relief
   - QR codes REAL and scannable (api.qrserver.com), dark-on-light on a white chip — never fake patterns
   - NFC contactless icon when the product has a chip
   - ⅛-inch rounded corners on all plastic cards
   - Client logos: remove white backgrounds via flood-fill from image borders (thresholding leaves compression-noise speckle); remap colors to foil gradients for dark stocks
   - Unlabeled data (names, titles, phones) = placeholders, marked as such on the proof
3. **Exports** — per concept: high-res JPG (~600dpi), flat + rounded variants. Re-captures always go to NEW filenames (asset caching serves stale files otherwise).
4. **Proof sheet** — one page, 17×11in: Peppermint logo header, client + spec line, all concepts in a labeled grid, mix-and-match note, disclaimer (foil simulated, placeholders pending), approval signature + date block. Deliver as JPG and printable PDF.
5. **Mockup prompt** — for Nano Banana / image models, uploaded alongside a card JPG. Must include: "Use the uploaded image as the card's printed artwork EXACTLY — do not redraw, reflow, or reinterpret the logo or any text," the substrate description (material, thickness, finish), foil light behavior (specular glints, raking-light sheen, stamping impression), scene (surface, key light, macro lens, shallow DOF, second card showing reverse), and "no hands, no watermark, color-accurate."

## Pitch assembly order (tell the operator)
1. Answer the client's stated doubt first, as a consultant ("etching can't carry your colors; foil can")
2. Mockup photo — before any numbers
3. Proof sheet with approval line
4. Price last, with reorder logic (design fee one-time; additions are cards, not projects)

## Forbidden patterns
- Fake/unscannable QR codes on anything client-facing
- Flat brand-color "foil" that undersells the technique
- Square corners on plastic cards
- Multi-line JSON (breaks the admin importer)
- Sending totals whose per-piece math doesn't check
- Shipping the pitch without flagging placeholder data
