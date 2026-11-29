# NFC chip programming: how it's done and how to price it · status

Started 29 Oct 2026 (Cowork, Austin chat, Bobbie). Austin: "we need to know… how to charge for it: one flat rate, affected by volume, or by the complexity of the data… ask all of our NFC third-party vendors."

## House rule (override 2026-10-29-nfc-preprogram-included)
We pre-program, lock and tap-test every chip, **included in the price**, never a separate customer line. Every NFC quote and order records who programs and what is loaded (NFC-SPEC-1, sent to Lovable 29 Oct ~16:40 UTC, `umsg_01m648g4b3fscamtpp1chpcvp7`, build only).

## What it costs us (cost book)
- `smart_card_rates.encode_per_card_cents` = **5¢/card** on the CARDMAKER rows (PVC, steel, wood, hybrid): "encode + lock +$0.05". Default `smart_card_settings.encode_default_cents` = 5.
- No setup fee recorded. One URL vs a unique URL list is not priced differently in our data (to confirm, see below).
- Austin: "It doesn't really cost us anything in China."

## How the market charges (Firecrawl, 29 Oct)
- **GoToTags** (US, encoding service): per tag, volume-tiered: $0.23 @50 · $0.19 @100 · $0.06 @1,000 · $0.05 @50k · $0.04 @100k+. [store.gototags.com/nfc-tag-encoding-service](https://store.gototags.com/nfc-tag-encoding-service/)
- **Seritag** (UK): "a setup fee and a per-tag fee", varies by product. [seritag.com/advice/encoding](https://seritag.com/advice/encoding)
- **Ubitap** (MY): RM0.30 (~$0.07) per tag, locking optional. [ubitap.com/encoding](https://ubitap.com/encoding)
- Pattern: Western retailers charge **setup + per tag, cheaper with volume**. Unique data per tag from a spreadsheet is normal and usually not a surcharge at the encoding step. Extras that do get charged: printed variable data (a QR that matches each chip), UID scan reports, and secure chips (NTAG424 SUN).

## Our pricing stance (until vendor answers say otherwise)
- Bake encoding into the landed cost at cost-book 5¢/card plus the normal markup. No line item, no setup fee to the customer.
- Variable printed data (a unique QR per card matching its chip) is a real cost: it goes into landed cost when asked for.
- Complexity: URL, vCard and plain-text data all cost the same to encode. Only the chip changes (NTAG216 for long vCards, NTAG424 for anti-copy).

## Vendor questionnaire PP-NFC-ENC-2026-10
Questions: stage of encoding (inlay vs finished card, automated vs one by one, lock + verify); setup vs per piece; same URL vs unique CSV; data type / chip; lock, test, UID list extras; per-piece price @50/100/500/1k/5k; matching printed QR; dynamic/UID URLs, NTAG424.
- Sent 29 Oct ~16:45 UTC (ZH + EN, info@):
  - Foison (nicole@foimet.com) `1a188888ad34bdc6`
  - Tianjun (wendyl@tjrfid.com) `1a188889f451c120`
  - Union (sale3@uswiots.com) `1a18888b181f6585`
  - Reply by Mon 2 Nov.
- **Held for the Bobbie reply round** (not a 4th email today to the 12 PP-BKC makers): CARDMAKER, Vigor, Strong Man, RFIDup, CLF, Kaisere, Goldbridge, ZBTech, Chuangxinjia, Custom Crafts, Jin Sheu, Logo Emblem get the same questions in their quote reply (see `claude/vendor-rfq/pp-bkc-2026-10/00-status.md`).

## Next
1. Log every answer here as a table (vendor · stage · setup · per piece by qty · unique vs same · extras).
2. If anyone charges setup or a unique-data surcharge, update `smart_card_rates.extras` for that vendor so the estimator prices it.
3. When NFC-SPEC-1 is built: Austin publishes; check QR-2026-1654 renders the NFC line.
