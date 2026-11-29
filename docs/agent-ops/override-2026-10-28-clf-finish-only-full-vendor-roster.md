# Override 2026-10-28 (Austin): CLF finish-only · whole vendor directory in every RFQ · Strong Man in metal rotation

Fold into `standing-overrides.md` on the next board run. Applies to every agent and chat that requests vendor quotes or assigns vendors (Quote Autopilot, Orders Autopilot, Estimators, RFQ listeners, Bob, Cowork chats).

**Austin, 28 Oct:** "It shouldn't be that requests for vendor quotes are just limited to Hank, Vigor, and CLF… take CLF out of our website and out of our rotation. I only want him there to finish current jobs." And: Strong Man Golden Card goes into the rotation of metal card quote requests; ask them for metal-NFC hybrid pricing and for a more elegant NFC build without a full plastic layer.

## Rules
1. **CLF = finish-only.** No RFQ, VQR, reprint, test or new assignment to CLF / Michael / sales@clfcard.com, ever. CLF only finishes the orders already on him: PP-2026-0620, 0672, RPP-0537, RPP-0528, 0685, 0736, 0751, 0775, 0789, 0828, 0904. Don't move those off him unless Austin or Francis says so (Austin: "finish current jobs").
2. **Vendor quotes go to the whole directory, not the portal three.** Pick recipients from `vendor_directory` + `vendor_capabilities` by capability rank (primary → backup → testing). Until VENDOR-ROSTER-1 is published, the portal "Ask vendor" only reaches Hank/Vigor; send directory vendors by Gmail from info@ (ZH first for China) and log them with `vendor.rfq_round_upsert` / `vendor.rfq_log`.
3. **Metal / metal-NFC / hybrid rotation:** CARDMAKER, RFIDup, Vigor, **Strong Man Golden Card** (`strongman`, testing rank since 28 Oct), plus Foison/Vistarts/Union where their capability rows fit. Always ask for (a) hybrid price and (b) a no-plastic / all-metal NFC option (slit / coupling frame, window, premium non-plastic back).
4. Awarding or assigning a job to a prospect (Strong Man, CARDMAKER, RFIDup…) stays Austin's gate.

## Data changes made 28 Oct (~05:00 UTC, agent SQL)
- `vendor_routing_rules` C1 "Metal, wood, NFC → CLF" → `retired`. Rollback: `update vendor_routing_rules set status='active' where code='C1';`
- `vendor_capabilities`: Strong Man added for metal, metal-nfc, hybrid-metal-pvc at `testing`. `vendor_directory.strongman` → viability shortlist, contact_status no-reply, last_contact 2026-10-28.
- **Not done (blocked by the session's safety check):** deleting the CLF rows in `vendor_product_mappings` (Metal, Wood, NFC → CLF, seeded 4 Mar). That mapping is why PP-0736, 0828 and 0904 were auto-assigned to CLF after the 15 Oct rule. VENDOR-ROSTER-1 deletes them in its migration. Until then: **any new metal, wood or NFC order that lands on CLF must be reassigned by hand before CLF is notified.**

## Why it matters
Three orders went to CLF after 15 Oct because of the 4 Mar auto-mapping, not by choice. Austin can't stand working with CLF, and the rule has been "no new work" since 15 Oct.
