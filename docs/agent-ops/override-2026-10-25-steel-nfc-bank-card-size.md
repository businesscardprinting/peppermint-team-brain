# Override 2026-10-25 (production fact, from the steel NFC maker via Orders Autopilot run 294): steel/metal NFC cards are bank-card size

Fold into `standing-overrides.md` on the next board run. Applies to Quote Autopilot, Quote Closer, Estimators, Studio, Prepress and every Cowork chat that quotes or renders metal NFC cards.

**Rule:** quote, render and proof every steel/metal NFC card at **3.37 x 2.13 in (85.5 x 54 mm, bank-card size)**. Never 3.5 x 2 for metal NFC.

**Why:** the maker builds steel/NFC cards only at bank-card size. The chip inlay, the anti-metal layer and the PVC carrier are all that size. 3.5 x 2 would need a new 4-part mould (more time and tooling).

**How we say it:** "bank-card size" (the money lint blocks the other word). One line, no fuss: same price, the chip and the layer that lets it read through metal are built to that size.

**Trigger:** PP-2026-0904 (Paul @ Cross Chartering) was quoted and proofed at 3.5 x 2 in brushed steel NFC. QR-2026-0889 (Leo) was already quoted correctly.

**Applied 25 Oct 2026 (Quote Autopilot 19:24 slot, ran 20:25 UTC):**
- QR-2026-1583 Ceally @ Ambrozi: v2 requote sent at 3.37 x 2.13 in with her layout changes, same price (msg a1899e77).
- QR-2026-1569 Brian @ Ascenda Arc: still says 3.5 x 2; handed to the Quote Closer to tell him on the next touch (inbox note to quote-closer). Options left untouched to protect his 10% first-order pricing.
- `curation_knowledge` 015d79d5 (draft, construction, metal/nfc) holds the rule for agents that pull relevant rows.

**Open idea (from orders-autopilot 294):** have the quote builder / smart-card estimator force 3.37 x 2.13 for steel/metal NFC.

Not covered: plain metal cards without NFC (sizes per their own maker).
