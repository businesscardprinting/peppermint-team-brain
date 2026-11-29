# PP-2026-0853 · Aaron Granoff @ Cloud Yachts · 00-status

**Order:** 500 business cards, 3.5 × 2 in, slightly rounded corners, 32pt soft touch. Front: CMYK yacht photo + Matte Silver 123M hot foil (logo, divider, tagline) + gloss spot UV on water and yacht. Back: rich black + Matte Silver 123M hot foil (everything incl. vCard QR). Edges: Matte Silver 123M, all four. $600 + $15 shipping (from QR-2026-1415). No hard date. Ship to the Michigan hub.
**Owner:** Orders Autopilot. **Stage:** approved (proof v3, written approval 19 Oct 13:37 UTC) → production, assigned to Hank (assignment 21927b9c), waiting on Hank's ack.

## 19 Oct ~18:05 UTC · foil code locked (Cowork for Austin)
- Austin: the foil is **Matte Silver 123M**. Before this, everything said only "matte silver", and the Production Key said "foil code: vendor to confirm".
- Updated (records only, the customer was not re-sent):
  - order item name + options → "Matte Silver 123M" (front, back, edges)
  - vendor assignment `final_specs.foil` + plates list + vendor_notes
  - proof v3 `notes`. The approved snapshot (sha 1e536b02…) is untouched. Records copy with 123M in the specs and finish map: `quote-attachments/messages/order-94929c3e-…/agent-1792433000888-PP-2026-0853_proof_v3_records_foil-123M.jpg`
- Plates: `FRONT_2-HF-MATTE-SILVER-123M_v03` and `BACK_2-HF-MATTE-SILVER-123M_v03`. These are renames; the content streams are byte-identical to the run 272 files. The Production Key v03 was re-typeset (Foil section, plate names, pay-attention line).
- Draft package **v2 `27cd370b`** replaces draft v1 `98dd7c29`. The publish command `18e829e1` is stuck "running" (the publish worker has been down since ~14:00 UTC, see the run 272/273 notes).
- Hank told: production message `bb9e467c` (EN + 中文, 4 files) and Gmail `1a15556ab508c310` on the job thread, cc Francis. Asked him to reply "123M OK".
- Internal order note (cmd `9b179563`) @Francis: publish v2, not v1, and add "123M OK" to the Hank WhatsApp ack list.
- New standing rule: `claude/agent-ops/override-2026-10-19-foil-code-in-file-names.md`. Inbox notes `d05be06a` (orders-autopilot) and `1c1d794d` (all).
- Build: `patch0853.py` in this folder (inputs: the v03 package files + proof_v3.jpg).

## Pending
1. Hank: "123M OK" + ship date and price. Set acknowledged_at when it lands.
2. Francis: publish package v2 by hand if the worker is still down.
3. Phone-scan a finished card (dense vCard QR in foil) before shipping.
