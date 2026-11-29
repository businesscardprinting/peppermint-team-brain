# Standing override, 28 Oct 2026 (Austin, Cowork, on QR-2026-1654 Bobbie): metal NFC is always explained as a hybrid, and priced like one

Austin: "We need to start explaining to people … that the metal NFC is done with a hybrid construction. The chip can't be scanned through the metal layer, so we glue it to a layer of plastic … It's not like you can just flip in an optional NFC button on a metal card … you're basically buying two cards and gluing them together … We're going to preload the unique data, finalize the design, vectorize anything that's not vectorized. All of this is baked in."

1. **Never write "solid metal NFC" or "solid stainless steel NFC" in a quote, option name, spec or message.**
   - Say: steel face bonded to a back layer that holds the chip, and the card taps on the back.
   - Customer line: "NFC can't read through solid metal, so the steel gives the weight and the look, and the back layer gives the tap."
2. **Tap side.** The default (hybrid) taps on the back.
   - If the customer's art puts "tap" text or a contactless icon on the metal front, move it to the back in the proof, or offer the window build (a small insert set into the steel under the icon; front tap, shorter range, priced per project).
3. **The back layer is styled, not "plastic-looking".** Match it to the steel (brushed print, solid colour) or use a deliberate contrast. UV print keeps colours consistent across both sides.
   - Keep large foil or metallic floods off the antenna area.
4. **Price it as two cards + chip + bonding + encoding** (hybrid rates), never as plain metal + an NFC add-on.
   - The `cm_steel_nfc` "all-steel NFC" price-list row is not the hybrid build. Until firm hybrid rates are loaded, treat quotes priced from it as medium-low confidence and RFQ the hybrid makers (CARDMAKER, Vigor, RFIDup).
5. **Say what's included**, in quotes and on the site: design finalised, anything non-vector rebuilt, unique link per chip if wanted, locked + tap-tested, proofs until approved, US ground shipping.
6. **Vendor routing gap.** The portal "Ask vendor" button sends metal/NFC RFQs to Hank by default (QR-1654 → VQR-0298).
   - For metal, NFC and hybrid builds, RFQ the card makers by email until the Supplier Desk can route them.
   - Never report an RFQ as sent to a vendor it didn't go to.

Front end: METAL-NFC-EXPLAIN-1 (sent 28 Oct, build only) adds the exploded diagram, FAQ and the guide-page fix. Research basis: Firecrawl scan, 28 Oct (V1CE, Pure Metal Cards, NFC Tagify, Mobilo, metaliccards, Federal Card Services patent US11315003).
