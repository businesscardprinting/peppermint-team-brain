# PP-2026-0872 · Jeremy Taylor · UNKANIVALI trading cards · VENDOR = HANK · 00-status

Updated 7 Nov 2026 ~13:30 UTC (Cowork, Austin chat). Internal only.

## Job
$1,135 + $95 48pt amendment = $1,230. Approved proof v3 on 23 Oct. Rare UNK-33 x40 (48pt, rainbow holo foil F+B), commons UNK-23/24/28/30/32 x20 (48pt, raised gloss UV F+B), 2.5x3.5 in, R3 mm corners, soft touch both sides. In-hand 15 Nov (USA). deadline_check said not_feasible as of 7 Nov.

## What went wrong (verified in DB 7 Nov)
1. **Hank never had usable files.** The only published package (v2, 24 Oct) holds 2 mislabelled v01 files ("FOIL_v01" are really UNK-23/24 CMYK v01). The correct 24 v03 plates sat in **draft** package v1 (108e5ba2) from 23 Oct on. The 27 Oct promise ("goes live in the portal today") never happened.
2. **Hank's complaint was recorded as his acknowledgement.** Assignment 96f8c21f acknowledged_at = 27 Oct 05:28 = his message "没有文件，我没看到文件" (no files, I don't see files).
3. The order sat in `proofing` and was hidden from his portal until 5 Nov. The `order.set_status` fix waited in pending_approval for Francis.
4. Hank's email replies (3 Nov "网页上没有看到订单", 5 Nov "我的订单里面不显示这个订单") reached the order with no body text.
5. Our chasers kept saying "the files are in the portal package". Jeremy was told on 2 Nov and 4 Nov that the cards were in production.

## Done 7 Nov
- Re-signed and downloaded all 24 v03 plates + proof v3. Rendered them against proof v3: they match. Colours are correct (no inverted rasters, no Decode arrays), trim 2.5x3.5 + 1/8 bleed, 0 fonts.
- Zip `PP-2026-0872_UNKANIVALI_print-ready_v03.zip` (56 MB: 24 PDFs, proof, contact sheet, EN/中文 README) went to Austin for WhatsApp.
- Emailed Hank in 5 parts with attachments, cc Francis: Gmail 1a1b62fa33584bbe (1/5, spec + rares + all masks/backs), 1a1b62fbbace99cc, 1a1b62fce4f4ce48, 1a1b62fe837ca7c1, 1a1b62ffe2e62394. Asked for receipt, a ship date, DHL by Mon 9 Nov, and the tracking number.

## Blocked from this chat (permission check)
- Publishing package v1 / superseding v2 (`order.publish_print_package`).
- Internal note on the order.
→ Francis or Austin: Release package v1 (24 v03) in the admin and supersede v2.

## Next
1. Hank: files OK + ship date + DHL. If he can't ship by 9 Nov, 15 Nov is gone. Austin decides what Jeremy hears (honest date + make-good).
2. Jeremy: he still thinks the cards are in production. Don't give him a date until Hank does.
