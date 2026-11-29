# Luxury Cards RO → US customers · blind DHL direct-ship test · 00-status

Opened Mon 16 Nov 2026 (Cowork, Austin chat). Owner: this chat. Internal only. Rule: `claude/agent-ops/override-2026-11-16-luxurycards-direct-ship-test.md`.

## Austin's decision (16 Nov)
- Three time-sensitive Luxury Cards (Bogdan / S.C. TIPO-MEDIA SRL) orders ship **direct from the factory in Romania to the US customers**, not via the Michigan hub.
- **We** buy the DHL Express labels on our account and send the PDFs to Bogdan; he prints them and sticks them on. Pickup at the factory **Fri 20 Nov**.
- Blind: shipper = Print Peppermint. Romanian origin may show, that's fine. No Luxury Cards / Tipo-Media / Bogdan anywhere the customer can see (label, invoice pouch, packing slip, box).
- A slightly higher rate is OK. Labels to Bogdan by Tue 17 Nov ideally, Thu 19 Nov at the latest.
- Austin: this is now the **backup plan for super time-sensitive overseas jobs** where the 1-3 days of hub receiving and reshipping would miss the deadline (see the override).

## The three orders (confirmed by Austin, 16 Nov)
1. **PP-2026-1097 · IRIS International.** Peter Mason, 27 Grand St, New York NY 10013, [phone removed]. Peter may switch to his office, so confirm before the label is made. Status: `claude/quotes/qr-2026-1898-iris-00-status.md`.
2. **PP-2026-0863 · WASHOUT.** Andy Zehnder, 25533 Spectrum, Irvine CA 92618, [phone removed]. Austin thinks Hank may also have worked on it (possible duplicate). He's leaving it as it is. Status: `claude/quotes/qr-2026-0362-washout-00-status.md`.
3. **Coastal Carolina magazine (mirror) covers** (QR-2026-1773, Zoe / Alli, 250 covers, ships to Conway SC). The order number and the exact ship-to name, address and phone are still needed. Status: `claude/vendor-sourcing/rfq-pp-mag-2026-11-00-status.md`.

## How
- **Account:** **DHL Express** with **import / remote booking** turned on (MyDHL+ import shipment, pickup in another country). Best fit: a DHL Express USA import account for Print Peppermint. Alternative: a German DHL Express business account with import turned on. Account opening is the critical path.
- **Browser:** the built-in browser pane on Austin's Mac answered on 16 Nov, so no switch to another app is needed. Austin signs in to MyDHL+ himself, then this chat fills in the shipments and downloads the label PDFs.
- **Each shipment:**
  - From = Print Peppermint at the factory street address in Romania. Bogdan's phone goes in the pickup instructions, not on the label.
  - To = the receiving person or site, with their phone (override 2026-11-16 direct-ship-receiver-contact).
  - **DDP**, with duties billed to our account.
  - Our own commercial invoice on Peppermint letterhead. Nothing from Tipo-Media goes in or on the box.
- **Customs:**
  - An EU export declaration is needed above about €1,000 per shipment. Ask DHL whether Tipo-Media can stay the EU exporter on the electronic filing.
  - US duty on EU goods is likely about 15% of declared value. That's the same cost as going via the hub.
- **Box estimates** until Bogdan sends real numbers:
  - IRIS: about 40×30×20 cm, 8–10 kg.
  - WASHOUT: about 25×20×15 cm, about 4 kg.
  - Coastal covers: TBD.

## Pending
1. Austin: which DHL Express account to use, or open one today. Then sign in to MyDHL+ in the built-in browser.
2. Bogdan (WhatsApp, Austin sending): box count, dimensions and weights, pickup address, Friday window, courier phone. No invoice or packing slip in the boxes.
3. Coastal: order number + ship-to. IRIS: confirm Peter's home vs office.
4. Build 3 commercial invoices → create 3 shipments → send the label PDFs to Bogdan → book Friday's pickup.
5. Real tracking goes to each customer after pickup. That's allowed, because this is the outbound parcel.
