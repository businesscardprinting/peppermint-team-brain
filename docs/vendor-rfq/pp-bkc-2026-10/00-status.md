# RFQ PP-BKC-2026-10 · Bobbie NFC keychain ×95 (metal + green plastic alternative, QR-2026-1690) + card update to 20 (QR-2026-1654) · status

Sent 29 Oct 2026 16:01–16:03 UTC from info@ (Composio gmail_havel-katik), one new thread per vendor, Chinese first + English below (Taiwan: Traditional Chinese + English), **cc Bailey (baileykingdesign@gmail.com)**, signature off. Logged in `vendor_rfq_rounds` (`f4da3986`, code PP-BKC-2026-10, quote_ref QR-2026-1690, reply_by 30 Oct) + 12 `vendor_rfq_recipients` (status `no-reply`). Internal only.

Austin, 29 Oct (right after his Meet call with Sydney Scalzo @ Bobbie): metal keychain with NFC, gold, probably thicker than 0.8 mm, hole + gold ring, 95 pcs, ~3 in long; quality over cost ("super high-profile client"); vendors may suggest the most luxurious build; pricing wanted **tomorrow**; include CLF ("even though I hate that guy"), card makers, keychain makers, Korea if any. The Wispr recording of the call only caught music before it started (no usable transcript); the brief came from Austin's message.

## Follow-up 1 · 29 Oct ~16:13 UTC: mirror gold + production method (in every thread, cc Bailey)
Austin: "mirror finish on the gold, not brushed… ask them how they plan on producing the piece."
- Gold is now **MIRROR (high polish), not brushed.**
- Asked each maker for its step-by-step method:
  - metal and thickness;
  - how the shape is cut (stamp / laser / CNC);
  - how the black lines + "bobbie®" are made (e.g. laser-engraved or etched channel filled with black enamel/ink), and channel depth;
  - mirror gold method (plating / PVD) and scratch + fingerprint protection (film, clear coat);
  - black back layer material and bonding;
  - chip position and sealing.
- Asked whether mirror costs more than brushed (price both if so). Card part unchanged. Deadline unchanged.
- Message ids: CARDMAKER 1a1887046b43dd2a · Vigor 1a188705a8ac6887 · Strong Man 1a188706d6cedb66 · RFIDup 1a188707f69d084f · CLF 1a18870908052975 · Kaisere 1a18870a67677027 · Goldbridge 1a18870badb8f4b6 · ZBTech 1a18870cf2968c20 · Chuangxinjia 1a18870e3103b03c · Custom Crafts 1a18870f549abfcf · Jin Sheu 1a188710984d9ebd · Logo Emblem 1a188711bdc2f399.

## Follow-up 2 · 29 Oct ~16:30 UTC: green thick plastic alternative + roll-out tiers (in every thread, cc Bailey)
Austin: green plastic with white print as a backup "in case the metal-plastic hybrid is too complicated or too expensive". Same size and shape as the gold concept: Sydney liked that taller shape better than another vendor's skinny 4 × 1.75 in green-metal concept (Austin agrees). He also said: thicker than 0.76 mm, chip inside, the same print on both sides, ask about CNC vs an injection mould (mould pricing is fine), qty ~90, maybe several hundred employees later.
- Attached `PP-BKC_plastic_alternative.jpg`: our gold concept recoloured green with white line art, with bilingual notes. The other vendor's drawing was NOT forwarded.
- Spec:
  - ~76 × 25 mm, bottle + bumps outline, 1.5–2.0 mm;
  - maker recommends the material: laminated multi-layer PVC / acrylic / injection-moulded ABS;
  - ideally green all the way through so no white core shows at the edge; Pantone green;
  - opaque white print, the same design on both sides;
  - NTAG215/216 inside, unique URL, locked, 100% iPhone test;
  - gold split ring (or silver, price difference?);
  - shape by laser / CNC vs cutting die vs injection mould, each explained with tooling cost.
- **Tiers now 95 / 250 / 500 / 1,000** for the plastic version. The metal version was also asked for 500 + 1,000.
- Message ids: CARDMAKER 1a1887f1f11e01e3 · Vigor 1a1887f33e92583c · Strong Man 1a1887f4a21e1033 · RFIDup 1a1887f625bc6c0d · CLF 1a1887f7863dc512 · Kaisere 1a1887f9543029e0 · Goldbridge 1a1887fac38860d9 · ZBTech 1a1887fc39670889 · Chuangxinjia 1a1887fdc16ab3d8 · Custom Crafts 1a1887ff1406c15e · Jin Sheu 1a188800a3b24658 · Logo Emblem 1a1888022d7836af.

## Card: pre-programmed only (Austin, 29 Oct ~16:15 UTC)
"On the 20 cards, we're going to preprogram them… make sure that's included in the specs list and the invoice… It doesn't really cost us anything in China." When card prices come back, use price (a) encoded + locked only; ignore (b) blank/unlocked.

## Questions held for the reply round (one message per maker, after their first quote)
Austin, 29 Oct: "Maybe we wait to see if the first quotes come back before we ask this."
1. **Black back layer shape (metal version):** how do they cut the black layer to the same outline: laser (black cast acrylic), CNC, or a custom die (PVC)? What does the shaped layer add to the cost?
   - If it's very expensive, ask for an alternative: a **slim rounded rectangle** at the same size (about 76 × 21–25 mm).
   - Only ask makers whose quote doesn't already answer it, or whose price looks inflated by the shaping. The plastic alternative already asks the cutting question for the plastic version.
   - Background:
     - Our plastic notes (`claude/policies/ai-render-translation.md`): 0.76 mm PVC is die-cut, never laser-cut; cast acrylic is laser-cut with a flame-polished edge.
     - No past CLF/Michael note on cutting plastic was found in the project.
2. **NFC encoding: process and pricing** (Austin, 29 Oct; same questionnaire as `claude/pricing/nfc-encoding-pricing.md`):
   - At what stage do they write the URLs (inlay before lamination, or the finished piece)? Automated encoder or one by one? How do they lock and verify, and how do they match each piece to its URL?
   - How do they charge: setup vs per piece; one URL vs a unique CSV; data type and chip (URL / vCard; 213 / 215 / 216); lock, 100% test and UID list extras; per piece @50/100/500/1k/5k; matching printed QR; dynamic/UID URLs and NTAG424.
   - Industry norm (Wallis Plastic, Voyantic): inlays are laminated, punched, then encoded and verified on the finished card, in bulk. Market pricing is setup + per tag, cheaper with volume (GoToTags $0.23 @50 → $0.06 @1,000).

## What they got first (16:01Z)
- `PP-BKC_keychain_reference.jpg` (Austin's render), `PP-BKC_keychain_build_sheet.jpg` (bilingual: ~76 × 25 mm, body ~21 mm, hole Ø5, ring Ø25, total 2.5–3.0 mm, exploded build A, alternatives B–D), `PP-BKC_line_art_logo.jpg` (Sydney's "Bottle to Boobs" line art).
- Card makers also got: client card mockup, our front render, new back macro render (cmd fe8a2782, render-2).
- NNN PP-NNN-2026:
  - ZH-EN to Strong Man, Kaisere, Goldbridge, Chuangxinjia, Custom Crafts.
  - EN to Jin Sheu, Logo Emblem.
  - Already sent 22 Oct to CARDMAKER, Vigor, RFIDup, ZBTech.
  - CLF none.
- **Metal keychain spec (gold now mirror):**
  - gold-plated brass or gold PVD stainless;
  - line art + "bobbie®" recessed and black-filled;
  - build A = 1.5–2.0 mm metal on a ~1.0 mm black back layer (0.8–1 mm larger all round) holding the NFC inlay, read from the back;
  - alternatives: B slit/coupling frame, C ferrite tag in a pocket, D resin-filled bottle cut-out;
  - NTAG215/216, unique URL, locked, 100% iPhone test, UID list;
  - OPP bag vs gift box;
  - air DDP Clinton Twp MI 48036.
- **Card update (card makers + Kaisere):** green hybrid CR80 at 20 (+50); how to make the green; Pantone control.
- Reply by **Fri 30 Oct 18:00 Beijing (10:00 UTC)**. Reply all, WhatsApp Austin +49 172 294 2938 once sent, no calls.

## Recipients
| Vendor | To | Thread | Items | Status |
|---|---|---|---|---|
| CARDMAKER | info@card-maker.com | 1a18865349affe3e | keychain + card | sent + 2 follow-ups |
| Vigor | enquiry@vigorsmartech.com | 1a188658ec42bcb2 | keychain + card | sent + 2 follow-ups |
| Strong Man Golden Card | 3001496771@qq.com | 1a18865c344c56f7 | keychain + card, NNN | sent + 2 follow-ups (WeChat 13925289292 if silent) |
| RFIDup (Jason) | jason_rfid@163.com | 1a18865ee68fe830 | keychain + card | sent + 2 follow-ups |
| CLF (Apple Chen) | sales@clfcard.com | 1a1886614eb2f15a | keychain + card | sent + 2 follow-ups (Austin's explicit exception) |
| Kaisere (new) | info@chinaiccard.com | 1a188664b129e741 | keychain + card, NNN | sent + 2 follow-ups |
| Goldbridge (new) | sales@goldbridgesz.com | 1a188667956675b2 | keychain, NNN | sent + 2 follow-ups (confirm factory) |
| ZBTech (Catherine) | Catherine@zbtechsz.com | 1a188669b625786e | keychain | sent + 2 follow-ups |
| Chuangxinjia | info@nfctagfactory.com | 1a18866bf8cf955a | keychain, NNN | sent + 2 follow-ups |
| Zhongshan Custom Crafts (new) | info@craftscustom.com | 1a18866e005fc13a | keychain, NNN | sent + 2 follow-ups |
| Jin Sheu (Taiwan, new) | service@js-pins.com | 1a188670b61073c2 | keychain, NNN EN | sent + 2 follow-ups |
| Logo Emblem (Taiwan, new) | aimee@logoemblem.com.tw | 1a1886730427c069 | keychain, NNN EN | sent + 2 follow-ups |

Not sent: Sunlan (possible trader), GS-JJ (US sales brand), Korea (no metal+NFC maker with an email found).

## Card-maker data already on file (other jobs, for comparison)
- CLF hybrid metal+PVC NFC CR80: $3.05/pc @100–150 (PP-BRC, 29 Oct 07:47Z), UPS ~$207/100 sets.
- RFIDup hybrid: $5.00 @100 / $4.50 @250, 15 days. Can't do the all-metal slit build.
- CARDMAKER hybrid: $3.70 @100 (price list). Encode + lock in the cost book: +$0.05/card.

## Research notes (Firecrawl scan, 29 Oct)
- Best-reading metal build: a gold plate on a non-metal back, with the inlay over thin ferrite (our build A).
- A ferrite tag in a metal pocket needs a close tap. The slit build is overkill at 95 pcs. A resin window must be ≥15–20 mm.
- Gold-plated brass is the classic luxury route. Gold PVD stainless wears best. Anodised aluminium gives white/silver laser marks, not black.
- Mirror gold shows fingerprints and fine scratches more than brushed: ask for film or a clear coat and individual packing.

## Next
1. **Fri 30 Oct ~10:00 UTC:** read the replies (search `PP-BKC-2026-10` in info@).
   - Build an apples-to-apples table here: metal (mirror gold) and plastic alternative at 95/250/500/1,000, tooling, freight.
   - Pick a maker and price QR-2026-1690 with two options: metal = our pick, green plastic = the lean backup with roll-out tiers. Landed × ~3.0–3.3x. Renders: mirror gold + green plastic.
   - Every option carries the `nfc` block: we program, unique links, locked, tap-tested.
   - Send to Sydney.
   - Card replies: firm up QR-2026-1654 ($595 @20, pre-programmed).
2. Then send one reply per maker with the two held questions above. Log the encoding answers in `claude/pricing/nfc-encoding-pricing.md`.
3. No listener was created (cost discipline). Nudge silent vendors once in-thread Fri ~12:00 UTC; Strong Man via WeChat if silent.
4. Awarding to any new maker is Austin's gate. Ask for a photo + tap video of piece 1.
