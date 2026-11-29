# Override · 29 Oct 2026 · Reorders match the spec of record; edge foil matches face foil; good misprints go to the sample pack

Source: Austin, 29 Oct 2026 (PP-2026-0545 Elnaz Torabi, missing gold edges + wrong thickness). Fold into standing-overrides at the next board run.

Austin, verbatim: "This should have been basically a straight reorder of the last one, but we seem to have fucked it up somehow." / "We need something to be the bible of truth that we note and cross-reference so any future orders are exactly consistent in their production plan." / "Usually, if there is foil on the front or back, we use matching foil. We don't need to use gold-painted edges, metallic ink, or anything like that."

## Rules
1. **Reorder = last order's spec of record.** When a returning customer orders the same card again, paper, thickness, colour, finishes, edges, size and corners copy the last shipped order exactly, unless the customer asked in writing for a change. Every quote, proof and vendor packet for a returning customer lists "Last order: <PP number> · <thickness> · <paper> · <edges> · <foils>" and calls out each difference. A difference nobody asked for is a stop, not a send.
2. **Thickness is always written.** Every vendor packet names the caliper (16/18/32/48pt or mm). "Same as last time" is never enough; the number goes on the packet.
3. **Edge finish on foiled cards = matching foil edges.** If the front or back carries foil, edges are foil in the same colour and finish as the face foil. No painted edges or metallic ink unless the customer asks for them.
4. **Approved proof beats the order line.** If an approved proof lists a spec the order line doesn't (edges, thickness, paper), the order line, invoice and vendor final_specs are updated before release. Any upgrade gets invoiced or written off on the record, never left silent.
5. **Good misprints go to the sample pack.** When a wrong-but-good set is reprinted on us, the hub (US fulfillment partner) emails us a prepaid return label (return-to name "Print Peppermint Returns"), we forward it to the customer, they keep a handful while they wait, and the returned set goes into sample pack stock. The customer may keep the whole set at half price instead.

## Why
PP-2026-0545: the customer reordered her May card (PP-2026-0182, 32pt-recorded, matte gold foil edges; her older cards visibly ~48pt). The new quote defaulted to no edges, the proof added gold edges, and the vendor packet carried neither the edges nor any thickness. Result: 250 cards wrong on two specs and a full reprint on us.

## System (in progress)
Spec-of-record design + Lovable prompt: `claude/production/spec-of-record/00-status.md`.
