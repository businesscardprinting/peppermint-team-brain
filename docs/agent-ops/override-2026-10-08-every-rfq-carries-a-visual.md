# Standing override 2026-10-08 (Austin, Cowork, after the PP-NFCP-2026-10 / Mad Systems RFQ went out text-only): **every vendor RFQ carries a visual. No visual, no send.**

Austin, 8 Oct 2026: "For every RFQ, whether the artwork is finished or not, you don't need to provide the print-ready vector artwork. You do need to provide at least the raster 2D proof or the Nano Banana production render simulation or something, so that they can visualize how the piece is supposed to be built… They need it spelled out exactly in detail so that there's no ambiguity… no matter who we're sending to, always include a visual, even if you have to make one."

What went wrong: the 26-vendor paper-NFC round (7 Oct) and its spec change went out as text + a text PDF. Vendors couldn't picture a duplex with a kiss-cut word, so they started texting Austin on WhatsApp to ask what it is.

Applies to every vendor quote request from any team or chat: the Ask-vendor / `vendor.request_quote` flow, multi-vendor RFQ rounds and their listeners, spec changes and nudges that change the build, Factory Direct, EU / nearshore sourcing, Hank, 4over, and any Cowork chat that emails or messages a vendor. Wins over older RFQ templates and over the 2026-10-03 "untick the art / specs only" line (already narrowed on 2026-10-05).

## The rule
1. **No visual, no send.** Every RFQ, and every spec change sent to vendors, attaches at least one raster image of the piece. Use the best thing we have, in this order:
   - the Nano Banana / Higgsfield production render (what the customer saw), and
   - the 2D layout or proof (raster), and
   - **always a build diagram** for anything multi-layer or multi-process (see 2). If we have nothing, make one. A simple, clear diagram beats a beautiful render that hides the construction.
2. **The build diagram ("spec sheet image")** spells the piece out so nothing can be misread. One PNG (plus a PDF copy), our real logo per brand policy, labels **EN + ZH** for China vendors (EN + local language where it helps elsewhere):
   - front and back flats at true proportions, with the size in mm;
   - an exploded side view of every ply / layer, top to bottom, with stock, thickness and what's printed on each face;
   - callouts for every process with location and size: cut lines (kiss vs through), foil/UV areas, emboss, edge colour, NFC chip position and keep-out distance;
   - colour builds (CMYK values, PMS numbers) as chips;
   - the process order as numbered steps;
   - quantities / versions and the question we need answered.
3. **Rasters only.** Print-ready vectors, plates and dies go only to the chosen vendor after Austin's OK (unchanged). JPG/PNG at a size that reads on a phone (≥ 1600 px wide) because many vendors forward it on WeChat/WhatsApp.
4. **Firewall unchanged in the text.** No customer name, email, phone, address or our prices in the message. The art itself may be shown (it's the job), with personal contact lines as placeholders per the Art Read rules.
5. **When a vendor pings Austin directly (WhatsApp/WeChat):** give Austin the same image plus a 2–3 line EN/ZH caption ready to forward, in the same session.
6. **QA hard fail:** any RFQ, spec update or vendor nudge that changes the build and carries no image attachment.

## First applied
PP-NFCP-2026-10 (QR-2026-1080), 8 Oct 2026: build-diagram sheet + customer render sent in-thread to all 26 vendors; see `claude/vendor-rfq/pp-nfcp-2026-10-paper-nfc/00-status.md`.
