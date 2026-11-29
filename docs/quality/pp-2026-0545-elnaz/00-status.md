# PP-2026-0545 · Elnaz (Ely) Torabi @ Ely & Mario Luxury Designs · missing gold edges + too thin

Updated 29 Oct 2026 ~17:10 UTC · Cowork (Austin chat). Internal only.

## Complaint
29 Oct 16:39–16:53 UTC, Google Voice [phone removed] + email to info@ ("Issue with order", 4 photos): no gold foil edges, and "the thickness is less than all my orders… all my orders from 7 years ago had the gold line with the same thickness." Her photos show her old card (lighter green, gold edge) visibly about 1.5x thicker than the new 32pt Racing Green card. Shipped 28 Oct (UPS 1Z1B446X0132743115).

## Spec history
- 2019–2020: first orders (Zendesk era; not in our DB). Old card in her photos: gold foil edge, noticeably thick.
- PP-2026-0182 (May 2026, 500, $595): recorded "32pt Green Uncoated, matte gold foil both sides, matte gold foil edge painting". Hank made it. Real caliper unconfirmed; asked Hank.
- PP-2026-0545 (Aug 2026, 250, $560): checked out the no-edge option ($692 with edges). She asked twice to confirm gold edges (18 + 19 Aug); proof v3 listed "Gold Painted Edges" and she approved it. The order line, the vendor assignment (`final_specs` empty) and the 3 PRF plates never carried edges or thickness. Hank made a plain 32pt card.

## Verdict
**Our fault.** It should have been a straight copy of 0182 and nobody compared it with the last order. No whoops invoice; the +$132 edge upgrade is written off (Austin: "it's fine since we kind of fucked it up").

## Plan (Austin, 29 Oct)
- Free reprint RPP-2026-0545: 250, same as PP-2026-0182 → same thickness (default 48pt pending Hank), matte gold foil edges matching the face foil (not painted, not metallic ink), Racing Green, same v03 plates, Next Day Air from the hub.
- Her 250 come back on a prepaid label; she keeps a handful; the returned set goes to the sample pack. She may keep the whole set at $280 (half price) instead.

## Done 29 Oct
- Hank emailed in the status thread (msg 1a1889cd6d6f2dee) with plates, proof v3 and 2 customer photos: spec, the 0182 thickness + foil code question, price, ship date, GO-photo rule, 50% discount ask.
- Handy (Nichole) emailed (msg 1a1889d561f9f98d): return label from her address to the hub, return-to name "Print Peppermint Returns", label PDF to info@ (not to the customer, firewall); returned cards → sample pack; reprint ships NDA.
- Francis emailed (msg 1a1889d5600f9f7b): what happened, create RPP-2026-0545 in the admin, fill final_specs, watch Hank's reply. Austin owns the customer thread.
- Elnaz emailed in her own thread (msg 1a1889d57f8f1c37, signed -Austin): apology, label coming, keep a handful, reprint matches earlier thickness + gold edges, normal production cycle, half-price keep option.

## Blocked / pending
- **Reprint order not in the system.** The Cowork DB insert (order, item, proof carry, quality case, reprint facts) was refused by the session safety check, so Francis creates it with Create Reprint. Internal hold note also refused.
- **WhatsApp to Francis not sent.** Austin's Mac stopped responding, so Chrome/WhatsApp Web and the Zendesk archive were out of reach.
- Hank: 0182 thickness + foil code, price, discount, ship date.
- Handy: return label PDF → forward to Elnaz.
- Zendesk archive check of her 2019 spec (needs the Mac): `zd.py who ely@elymario.com` / `torabi.eln@gmail.com`.

## Next step
Hank answers → Francis puts thickness + price on RPP-2026-0545 and releases → GO photo checked against her old card → NDA ship → spec of record written for her (`claude/production/spec-of-record/00-status.md`).
