# VENDOR-CRM: one living vendor database: status

Started 2026-10-07 (Cowork, Austin's ask). Internal only: never customer-facing, never sent to any vendor (Hank included).

## 9 Oct 2026, ~15:30 UTC: CLF replacement ranks + Alibaba scan loaded (Factory Direct chat, Austin)
- **/admin/vendors is live** (route returns 200; a fake admin path returns 404). Francis emailed where it is and how it works (msg 1a12146eef9b531c, francis.diman@gmail.com).
- **CLF replacement ranks** (`vendor_capabilities`, 34 rows):
  - **Vigor:** primary for pvc, pvc-spot-white, pvc-foil, nfc-pvc and combo-card; backup for frosted-clear-pvc (chip may show), hybrid, metal and wood (all via partners).
  - **CARDMAKER:** primary for metal, metal-nfc and wood-nfc; backup for PVC ($60 setup per run).
  - **RFIDup:** primary for hybrid-metal-pvc (in-house, 8-stage QC, 100% prepay).
  - **Foison:** testing (unplated matte stainless, MOQ 100 per design).
  - **Union / Tianjun / ZBTech:** testing.
  - **CLF:** `no` on everything.
- **Open CLF orders, routing** (decisions and placement stay with Austin, Francis and the Orders Autopilot; the RFQ listener owns vendor threads):
  - 0685 → Vigor.
  - 0620 → RFIDup (urgent, Oct 14–21 window).
  - 0669 → Vigor.
  - RPP-0537 → RFIDup, waiting on the customer.
  - 0529 replacement → quote first with the hidden-chip rule.
  - RPP-0528 → PP-NFCG pick on Monday.
  - 0672 and 0634 stay with CLF (finishing / shipped).
  - 0604 → locate the box; reprint at Vigor if needed.
  - Rule: CLF confirms nothing has started and is told to stop **before** any reassignment. First orders with prospects, and any payment, are Austin's call.
- **Alibaba scan** (3 Firecrawl agents, ~72 calls): 135 new prospects (`ali-*` slugs) plus notes on 11 existing ones, 386 in the directory in total.
  - Categories: cards (NFC/PVC/metal/wood/tags), paper (business cards, labels/stickers, envelopes/letterhead, invitations, hang tags) and packaging (rigid, folding, mailers, bags, pouches, tissue, advent).
  - Each note gives the rank within its category (reliability → volume → rating), years, on-time rate, reply time, rating, reviews and MOQ.
  - Data is unverified: store pages are captcha-blocked, so it comes from listings.
  - Likely traders are marked viability `no`. 18 strong picks are marked `maybe`.
  - CLF's own Alibaba stores are clfcard and clfcardhk. **`colorful` and `ali-cqklf` must be identified before any contact.**
  - Alibaba's "Top ranking" pages rank products, not suppliers. Supplier ranks only show as badges on store pages.
- **Next:** a VENDOR-HUB-2 / Supplier Desk job. It adds a "New quote request" button in /admin/vendors that sends from the platform, routes replies into the vendor thread via a reply-to token, and translates ZH/EN (spec: `claude/finance/factory-direct/supplier-desk-spec.md`). It needs Austin's go and a choice of sender address.

## Where it lived (8 Oct 2026, 20:40 UTC; now published, see above)
- **`/admin/vendors` on the Lovable site is BUILT and LOADED, waiting for Austin's Publish.** Tabs: Directory, RFQs, Move work, To grade, Compare; vendor page at `/admin/vendors/<slug>`. Roles: owner, admin (Austin, Francis), order_processor (Bailey). Designers, vendors and customers see nothing (RLS tested).
- **Until publish:** the Vendor Quote Board (Claude artifact, https://claude.ai/artifact/5CdkyPDfyaGv8MfgnXiZUh) is still the place to look. Francis needs Austin to share it with him (only Austin can).
- **After publish:** the admin page is the source of truth; the board is retired.

## Log
- 17:08 UTC: not sent; HOUSE-SPEC-2c running, 2d queued.
- 19:01 UTC: VENDOR-HUB-1 sent (`umsg_01m4ee7qr2fjqvmqwx23gdkw9w`).
- **Build result:** commit `5c846990`, 23.3 credits. Full build + type check exit 0; 11 scoring/RLS tests pass. CLF seeded `dropped` with "Dropped 8 Oct 2026. No new work or reprints."
- **20:35 UTC board import (agent SQL, idempotent by slug):** 246 board vendors added as prospects, 4 existing rows updated (4over, CLF, Hank, Vigor; their status/kind kept). Directory = 251 (13 shortlisted). 17 RFQ rounds (16 board codes + `PP-NFCG-2026-10` Jemm green). 354 round entries; a vendor in only one round gets its board status there, others start as `unknown`.

## Gaps left by the build
- No 1280/390 px screen check yet (Lovable couldn't sign in as staff). Check after publish.
- No form to create an RFQ round in the page; rounds come through the agent actions (`vendor.rfq_round_upsert`, `vendor.rfq_log`).
- The 6 `vendor.*` actions work for agents but aren't on the manual-staff allowlist (that file was off-limits in this job).
- `PP-NFCG-2026-10` (Jemm green, 19 makers) has no recipients logged yet; its listener should log replies with `vendor.rfq_log` once published, or on the board until then.
- Prospects have no capability ranks yet (`vendor_capabilities` empty); the board's `can`/`cant` are on each row.

## Open orders still assigned to CLF in the platform (8 Oct, 17:05 UTC)
None acknowledged, none tracked. Francis to confirm with each what CLF has actually started before reassigning. After publish these show in /admin/vendors → Move work.
- PP-2026-0685 (3 spot PMS + white underbase), assigned 30 Sep
- PP-2026-0620 (gold metal NFC), 23 Sep
- PP-2026-0669 (MC business card print), 23 Sep
- RPP-2026-0528 (Jemm green NFC reprint), 21 Sep → already out to 19 makers, RFQ PP-NFCG-2026-10
- PP-2026-0672 (hybrid NFC + Spotify pre-load), 17 Sep
- RPP-2026-0537 (team NFC hybrid metal, 3 sets), 17 Sep
- PP-2026-0634 (metal cards), 12 Sep
- PP-2026-0604 (combo card, snap-off tab + hole), 27 Aug
- PP-2026-0529 (custom plastic + NFC setup), 26 Aug, revision requested

## Rule for every listener / RFQ chat
- **Until Austin publishes:** keep upserting the board's `vendors` docs as before (ArtifactData `update`, pin `if_version`), and also write the same change to `vendor_directory` / `vendor_rfq_recipients` by SQL so the two don't drift.
- **After publish:** use the Ops Bus actions `vendor.directory_upsert` / `vendor.rfq_log` only; stop writing the board.

## Background
- Google Sheet ruled out: no link to orders or vendor assignments, and a second copy to keep in sync.
- Austin's 8 Oct morning request ("Vendor relationship management system" chat) was the go-ahead; that chat wrote the spec but stopped before sending it.
- Cost capture on vendor jobs: Apr–Jun 47%, Jul–Sep 0%. The To grade tab fills missing costs/tracking as jobs are graded.

## Next
1. Austin: Publish (the build is green). Share the board with Francis meanwhile.
2. After publish: check /admin/vendors at laptop and phone width; Francis works the Move work list through /admin/production/routing.
3. Small follow-up job (when there's a reason): RFQ round form + allowlist the vendor actions for staff.
4. Listeners switch to the Ops Bus actions; board retired.
