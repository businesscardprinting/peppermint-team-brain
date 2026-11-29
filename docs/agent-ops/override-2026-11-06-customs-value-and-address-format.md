# Override · 6 Nov 2026 · Customs value + address formatting + shipping service (Austin, Handy chat)

1. **Customs value = the real retail price the customer paid for the goods** (shipping excluded), on every international shipment. Never declare lower. For free reprints and replacements, declare the original order's value and mark it "Replacement, no charge, for order PP-…". (Austin: "put the real retail value"; insurance at about $1 per $100 is fine.)
2. **Country of origin = where the goods were made**, not the ship-from country. This is a legal requirement and overrides the firewall's "production location" rule on the commercial invoice only. Nowhere else.
3. **Duties: we pay (DDP) on customer orders.** The carrier label must carry the shipper-billed duty setting. A tick in our portal is not enough on its own.
4. **Addresses display in clean Title Case.**
   - Only fields typed all-lower or ALL-UPPER are changed.
   - States become 2-letter codes, ZIP stays text, company casing is never touched, and the raw input is kept.
   - Built in HUB-TIDY-1 (`umsg_01m6rkqzg2f7nszhy42amgd746`).
5. **UPS Ground is the default for everything, sample kits included** (Austin + Suzanne, 6 Nov: speed, deliverability, reliability; "the postal service is lame").
   - The kits-on-USPS idea is withdrawn.
   - Lovable was told to drop it from the parked HUB-TIDY-1 SQL (`umsg_01m6s300byfjct2gmhdzqphzd7`).

Canonical doc for Handy: the "Customs and duties: our side" tab in claude.ai/artifact/RQbo417bouhv5NMbsA3DUT. Fold into standing-overrides.
