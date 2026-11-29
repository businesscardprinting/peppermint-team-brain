---
name: reorder-guardrails
description: Austin's push for order-processing guardrails, starting with flagging reorders so team and vendor reproduce the last order exactly; read when reorders, spec of record, order-entry errors or vendor spec mix-ups come up
sources: [cowork]
aliases: [spec of record, reorder flag, order-processing guardrails]
---
- [stated] Sees sloppy order-processing errors (not verifying specs, not double-checking) as Print Peppermint's main issue since the start and the thing that could kill it as it scales fast; they turn profitable orders into losses
- [stated] Wants an obvious reorder label/alert in the system so the Peppermint team, and especially the vendor, know an order is a reorder, check the artwork and reference the previous production plan
- [stated] Rule: a reorder is assumed to be produced identically to the last order unless the customer specifically asks for a change (e.g. thickness, foil colour)
- [stated] Reorders get signalled inconsistently: sometimes the customer says so, sometimes they use the customer-portal reorder button, which customers haven't been trained to use well
- [stated] Trigger case: PP-2026-0545 (Elnaz), wrong thickness and missing gold foil edges on a reorder; wants it added to the Lovable dev work (Oct 2026); see [[print-peppermint-order-flow]], [[quality-control-team]]
- [stated] Wants complex jobs (lots of changes, multi-piece sets) to require a phone call with the customer so the production plan and their expectations line up; goal is to avoid reprints without being so strict that projects stall
- [stated] Wants layered fail-safes before the point of no return: designers check proof vs specs, order processors double-check, vendors as the last fail-safe; post-payment additions must be priced and invoiced as an amendment
- [stated] (30 Oct 2026) Weighing abandoning PDF as the proofing mechanism: proof would live in the admin/customer portal, pull the line-item specs from the order and keep them consistent, with the visual as JPG/PNG/SVG/PDF; wants to discuss and see UX/high-fidelity mockups before dev; customers see only the proof, vendors see proof + print-ready files
- [stated] (12 Nov 2026) For a straight reorder where the customer confirms the old artwork is right, there's no need for a duplicate proofing round; wants Lovable to let the quote pre-approve the proof for such reorders
