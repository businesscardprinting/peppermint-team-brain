# RFQ PP-NFCP-2026-10: multi-ply paper NFC card with cut-through windows (Mad Systems exercise): status

**Owner:** this RFQ round and its listener ("Paper NFC RFQ listener"; **not created yet, waiting on Austin's OK**, see Log). Started 2026-10-07 by Cowork at Austin's request, after his call with Olivia Callen @ Mad Systems (QR-2026-1080, quote id `1a309101-cc46-47e6-97e4-84771313ae0a`). Austin first called it **an exercise**; later on 7 Oct he decided to win the job (requote sent, see `claude/quotes/qr-2026-1080-mad-systems-00-status.md`).

**Internal key (never share with vendors):** the client is Mad Systems (Olivia Callen, olivia@madsystems.com, phone [phone removed]). Vendors see only "RFQ PP-NFCP-2026-10" and Print Peppermint. **Exception:** Hank already knew this job as QR-2026-1080 from earlier price requests, and his reply went into that same thread.

## ✅ 8 Oct ~08:07 UTC: visuals sent to all 26 in-thread (Austin: vendors were WhatsApping him, they couldn't picture the card)
New standing rule: `claude/agent-ops/override-2026-10-08-every-rfq-carries-a-visual.md` (no visual, no send).
- **Sheet 1 "What it looks like"** (render adf4004b + 5 numbered callouts, EN + ZH) and **Sheet 2 "How it is built"** (front/back flats at 89 × 51 mm with NFC position, exploded side view of both plies, colour chips, process order, what to quote). Back contact lines are placeholders.
- Files: workbench `/mnt/files/rfq-pp-nfcp-2026-10/visual/` (JPGs + PNGs); generator `claude/vendor-rfq/pp-nfcp-2026-10-paper-nfc/visual_sheets.py` (reuse it as the template for future RFQ build diagrams). Austin got both JPGs in Cowork to forward on WhatsApp.
- Send log: `/mnt/files/rfq-pp-nfcp-2026-10/visual_send_results.json` (26/26 ok, attachments verified on Union and Hank). China vendors got ZH + EN; Hank got a short EN note (card without NFC + can his shop insert our inlays?).

## Replies so far (as of 8 Oct 08:00 UTC)
- **Metapaper (Axel), 8 Oct 07:56 UTC, NEEDS AN ANSWER (Austin's call):** they only work with **Multiloft**. Soft-touch Multiloft exists only as trial cartons in the EU; no experience with raised UV on it; Pantone = small offset, fine. **Problem:** Multiloft has glue on one side and they can't print the inside, so after the laser cut the window would show glue / unprinted stock, not red. Alternative: regular paper + soft-touch cello, laminated, chip glued inside (slight bend). We acknowledged and said we'd answer on the two routes separately.
- **Xinye (Tiny), 8 Oct 00:17 UTC:** colleague "Angie" will follow up.
- **GSRFID, 8 Oct 07:28 UTC:** forwarded internally ("same person as the other NFC email"); no quote yet.
- Others: no reply yet. Some are contacting Austin on WhatsApp directly; log any WhatsApp prices on the board.

## ⚠ SPEC CHANGED 7 Oct ~18:01 UTC (sent to all 26 in-thread, text only)
This build replaces the triplex below.
- **Plies:** 2 (duplex), ~32pt, **both white soft-touch**. No black dyed paper.
- **Top ply front:** CMYK. Muted black C50 M30 Y30 K100, water illustration in rich black C60 M40 Y40 K100, one word reversed to white.
- **Raised UV:** ~50 µm, on the water only.
- **Cut:** one word (~44 × 15 mm) laser kiss-cut through the top ply after bonding; counters stay.
- **Bottom ply:** 485 C on both faces; the back has white knockout text per version.
- **NFC:** NTAG213 between the plies, bottom-right (front view), ≥6 mm from the cut.
- **Edges:** painted 485 C.
- **Also asked:** the same card on smooth white uncoated paper, with a clear raised gloss.
- **Spec update message ids:** in the workbench, `/mnt/files/rfq-pp-nfcp-2026-10/spec_update_results.json`. Hank's is msg 1a1178809b553e2a.
- **Print-ready plates v01:** on the quote (internal note e9eab68f). They go only to the shortlisted maker, with Austin's OK.

## Original spec sent 15:59 UTC (superseded above)
- **Size and build:** 89 × 51 mm, ~0.8–0.9 mm, triplex.
  - **A:** black dyed paper, with windows cut through A and raised UV.
  - **B:** white paper printed solid 485 C.
  - **NFC inlay:** between B and C, in a no-cut zone, antenna ≥3 mm from any cut.
  - **C:** back ply, printed.
  - **Edges:** painted 485 C.
- **Quantities (Austin, 7 Oct):** 2 sets × 1,000 + 2 sets × 750 = 3,500.
- **NFC:** one URL per version, encoded and locked; 100 % tap test.
- **Shipping:** air DDP/DAP to Handy MI 48036.
- **Also asked for:**
  - the price without NFC;
  - process order, laser vs blade, how they'd hide the inlay;
  - paper brands (Hyacinth?) and sample books;
  - first-card photos and a tap video.
- **Reply by:** Wed 14 Oct.

## Files
- **RFQ PDF** (3 pages, EN + ZH): `Print-Peppermint-RFQ-paper-NFC-multiply-card.pdf`, attached to every first send.
- **Visual sheets (8 Oct):** see the ✅ block above.
- **Generator, PDF and send logs:** in the Composio workbench at `/mnt/files/rfq-pp-nfcp-2026-10/`.
- **Board:** Vendor Quote Board https://claude.ai/artifact/5CdkyPDfyaGv8MfgnXiZUh, project chip "Paper NFC 3,500".
  - db: project `madsys-paper-nfc-2026-10`; rows `quotes/madsys-<key>`.
  - Client price now real: $6,950 soft-touch / $5,900 uncoated (sent 7 Oct). The landed target to beat is ≈ $2,550 / $2,290.

## Sent 2026-10-07 15:59–16:01 UTC from info@
26 emails, PDF attached, 0 bounces.

**Existing card vendors** (new subject line, same contact):

| Vendor | Thread | Note |
|---|---|---|
| Union (Bella, cc sale@usocard.com) | 1a117174ffa4f400 | |
| RFIDup (Jason) | 1a117175d5b0f16c | |
| Focused | 1a117176b16913f4 | |
| Chuangxinjia | 1a117177952c1003 | |
| MoreRFID | 1a11717860e65b12 | |
| Vigor (Barry) | 1a1171799be2cff1 | Paper NFC made by a partner |
| Tianjun (July) | 1a11717a459da6f2 | |
| CARDMAKER (Will) | 1a11717b3b5f33a9 | Asked for a no or a referral |

**Hank:** thread 1a10bbe4dbf37c93 (msgs 1a117191550db254 + spec update 1a1178809b553e2a + visuals 1a11a8dd05e32238). He was asked for three things:
- the card without NFC;
- whether his shop can laminate inlays we supply;
- a referral to a paper-NFC maker.

He said on 5 Oct that he can't do paper NFC.

**New, China** (ZH + EN):

| Vendor | Email | Thread |
|---|---|---|
| JZRFID | card003@jzcards.com | 1a11717c15fe6f7c |
| Nexqo | sales@nexqo.com | 1a11717d1f278b83 |
| Xinye | Tiny@xinyerfid.com | 1a11717e17e43d04 |
| D.O RFID | info@dorfidtag.com | 1a11717f678155c8 |
| DTB | sales@dtbrfid.com | 1a1171808f8f6852 |
| Mind IoT (no stone paper) | sales01@mind.com.cn | 1a117181bde1c881 |
| SunRise | sales@sunriserfid.com | 1a117182cdba7a7a |
| RZX | rzxsales@szvipcard.com | 1a117184676f425e |
| GSRFID | info@gsrfid.com | 1a117185d0714142 |
| RFIDHY | nfc@rfidhy.com | 1a11718728c96fbd |

**New, India:** CMS Ident, info@cmsident.com, thread 1a11718808acaa8c. A weak lead.

**New, Europe and other** (EN):
- **Chroma** (Multiloft NFC, PL): online@chroma.pl, thread 1a1171898e66e9b7.
- **Metapaper** (Stuttgart): service@metapaper.io (Axel: a.scheufelen@metapaper.io), thread 1a11718a9283459d. It ships EU/UK only, so we asked for a quote delivered to Berlin.
- **Inna Perspektywa:** wyceny@innaperspektywa.pl, thread 1a11718c56fccaeb.
- **Sinnup:** office@sinnup.com, thread 1a11718d4e91cc71.
- **Variuscard:** office@variuscard.com, thread 1a11718e5bd67835.
- **RFID Paper** (MY, NFC-embedded sheets): sales@rfid-paper.com, thread 1a11718fe00cc322.

**Deliberately not sent:**
- Foison and PeaKeen: metal only.
- ZBTech: paper stickers only.
- **Hank's source workshops:** Factory Direct owns first contact (Fri 9 Oct). Handoff: `claude/agent-ops/handoff-2026-10-07-paper-nfc-rfq.md`.

## Listener rules
- Answer only on the threads above, and quote **the 7 Oct spec change (duplex soft-touch)**, not the triplex. Point vendors to the two 8 Oct pictures when they're unsure.
- Reply as Austin. Push toward a firm quote on the soft-touch build plus the uncoated alternative.
- Log every price on the board: options, setup, freight, landed_total_usd for all 3,500, lead time, pros/cons and status.
- Never pay, order, accept a PI or sign anything.
- Never name the client.
- Plates and art go to the shortlist only, with Austin's OK.
- Nudge silent vendors once on Mon 12 Oct and once on Thu 15 Oct, then stop.
- Close the round on Fri 16 Oct with a pick for Austin.

## Log
- 2026-10-07 16:05 UTC: round sent (26). Metapaper replied (EU/UK only); answered. Board seeded.
- 2026-10-07 16:10 UTC: **the recurring listener was NOT created** (blocked by the permission check; waits on Austin's OK). The prompt is ready: every 4 h Berlin, ~$1 per run, closes Fri 16 Oct.
- 2026-10-07 ~18:01 UTC: spec change sent in-thread to all 26 (0 failures). The customer was requoted at 17:59 UTC.
- 2026-10-08 ~08:07 UTC: visual sheets (render + build diagram, EN/ZH) sent in-thread to all 26, 26/26 ok. Austin's new rule: every RFQ carries a visual.

## Next
1. Austin: pick a route for Metapaper's Multiloft glue/inside-print problem (or drop them). Default if silent by Fri 9 Oct: tell Axel we need the window to show red, so only the "regular soft-touch + glued chip" route works for us, and ask him to quote that.
2. Create the listener (needs Austin's OK) or keep handling replies from Cowork.
