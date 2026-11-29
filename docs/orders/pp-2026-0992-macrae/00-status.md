# PP-2026-0992 · Scott MacRae (Santa Barbara) · 5x7 photo holiday cards + A7 printed envelopes · 00-status

Updated 11 Nov 2026 ~07:00 UTC (Cowork, Austin chat). Earlier today, same chat: envelope sourcing. Internal only.

## Now
- **Austin approved the 4over route** (11 Nov: "for 4over, we can definitely do these").
- **Print files package v3 published** on the order: package `1800c43d`, cmd `ab844618`. Archive only, `notify_vendor: false`. It supersedes v2 `bf86afd7`. Contents:
  - `PP-2026-0992_CARD_FRONT_1-CMYK_v02B.pdf`: option B, unchanged.
  - `PP-2026-0992_CARD_BACK_1-CMYK_v02.pdf`: unchanged.
  - `PP-2026-0992_ENV-A7_BACK_1-CMYK_v02.pdf`: new.
    - Same art and position as v01.
    - Page enlarged to the 4over A7 back template (7.375 x 5.375 in, TrimBox 7.25 x 5.25).
    - Vector, outlined, DeviceCMYK.
  - `PP-2026-0992_ENV-A7_BACK_v02_on-4over-template_CHECK.jpg`: reference only.
- **Envelope check against the 4over template:**
  - Art sits 0.42–1.47 in below the top fold, centred.
  - Flap safety runs to about 2.40 in; the flap edge is about 2.53 in.
  - 0 ink pixels touch the fold or safety lines. The proof v1 flap-depth flag is cleared.
- **Card files meet 4over spec:** 5.125 x 7.125 in page (1/16 in bleed), TrimBox set, CMYK 300 ppi.
- **Zip `PP-2026-0992_PRINT-READY_v3.zip` (14 MB)** went to Austin in chat for WhatsApp. It holds the README, the 3 print PDFs, the approved proof v2 and the template check.
- **Backup email to Francis** sent from info@ (Gmail `1a1c95cdee0eaab4`) with the full 4over specs, links to the envelope file and the check, and a pointer to package v3 in admin.
  - Gmail can't attach workspace files, so the email carries links only. The card files are in admin and in the zip.

## Order
- Paid $495 on 2 Nov (QR-2026-1735). 150 sets. Proof v2 option B approved 5 Nov 20:26 UTC. In hand by Mon 30 Nov.
- Owner: Francis (claimed 11 Nov 04:53 UTC).
- Ship ground to Scott MacRae, 1509 Knoll Circle Drive, Santa Barbara CA 93103.

## 4over keying (Francis)
1. **Cards:**
   - 5x7 flat, 16PT Matte (no UV), 4/4 full bleed, 150 or the nearest run.
   - Front = v02B. Back = v02.
2. **Envelopes:**
   - Product `70LBNT-ENUCD-5.25X7.25` (Majestic > Natural, 70lb, digital, pre-converted). uuid `5410c0e7-739a-48c9-88cf-c2431381b580`.
   - Colorspec **0/4** (back flap only), runsize **250**, **4 business days**.
   - File = ENV v02.
   - Catalog cost $117.83 (100 = $76.25).

## Why it was stuck (11 Nov)
- **Not keyed at 4over.** Vendor assignment `f5159f12` had no ack.
- **Wrong ship window.** On 10 Nov Scott was told "ships Dec 1–3". That came from `deadline_check` using the 21-day custom default (`route_default`), which treated the envelope as a custom convert job.
- **Wrong board fact.** The 5 Nov FACT "4over A7 envelopes are white only" was wrong: white, linen, natural and pearl all exist.
- **Landed estimate on the 4over route:** ≈ $210 → about 2.35× on $495. Expected in Santa Barbara around 20–24 Nov.

## Backups (new vendors, Austin's gate)
- **Smartpress:** A7 Linen/Felt Natural, back full colour, 1–3 business days, reseller program + blind shipping. $140 shown at 150.
- **PrintsWell:** A7 natural/ivory, CMYK $0.24/side. About $90 for 150 (estimate).
- **Gold Image:** LA, natural stocks, 3 business days, min 250.

## Next
1. Francis keys both jobs at 4over and posts the two job numbers on the order.
2. Scott gets a corrected ship window (around 20–24 Nov delivery). Francis owns the thread; Austin decides the wording.
3. Austin: verdict on the envelope routing rule below, then it goes into standing-overrides.

## Proposed routing rule (needs Austin's verdict)
- **4over route:** printed A7 / A2 envelopes on white, linen, natural or pearl with CMYK on the front and/or back flap (4/0, 0/4, 4/4). Quick Ship timing, 4 business days.
- **Custom route:** black or coloured stock, white ink, foil, liners, edge-to-edge flood.

## How-tos learned this chat
- `files.sign` via `agent_commands`: `agent_name` orders-autopilot, `acting_user_id` 1577f4c6…, a unique `idempotency_key`, payload `{actor, files:[{bucket,path}]}`. Returns 15-min URLs.
- `agent_upload_ticket` PUT returns a **1-year signed URL**, which works for email links. It refuses zip and text mime types.
- `order.publish_print_package` needs `order_id` set as a column on `agent_commands`, not only in the payload.
