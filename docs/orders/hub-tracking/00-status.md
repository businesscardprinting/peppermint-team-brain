# Hub tracking (vendor group boxes → Handy → customer): status

Started 28 Oct 2026 (Cowork, Austin's ask: store Hank's "Shipping List" sheet and build it into the vendor portal, so order status can be answered automatically and upgrade costs managed).

## Source
- Hank's Google Sheet "Shipping List" (tab 工作表1): https://docs.google.com/spreadsheets/d/1LRaNTlnkW88LFWMVygq5BqiHggWxOBSao-O8UuOoCd0/edit
- The portal tables `vendor_shipments` + `vendor_shipment_orders` already existed. Hank used them March to June, then switched to the sheet.
- Why the old portal lost (Lovable's read, 28 Oct): ShipOrdersModal = tick orders from a long English list + type carrier/tracking in a modal, 5–15 clicks per box; no cartons, no partials ("PP303（part）", "PP678-1/2"), no mislabel notes, English only. The sheet is one row per order.

## Shipped (28 Oct)
- **Backfill (SQL):** 6 boxes and 58 order links from 13–28 Oct.
- **HUB-TRACK-1** `umsg_01m60s5ramffeav88xs7ksr7eg`: built, NOT clean yet. Lovable's reply (~08:38):
  - Migrations 0605–0611 applied: `vendor_shipment_cartons`, new shipment/order columns, 72 h vendor edit window, Handy read policies + `handy_receive_shipment` RPC, `hub_track_settings`, `order_hub_eta`, `hub_shipment_sweep`, `agent_order_context` carries `hub_eta`.
  - Backfill parsed: 14 cartons from the 6 October boxes; Mar–Jun rows `source='portal'`, Oct rows `source='backfill'`.
  - `order_hub_eta`: 0659 → at_vendor, late, "expected 2026-11-09 – 11-10" (low confidence). 0657 → in transit, waybill 5101487613, 2 cartons, hub ETA 27 Oct (wrong: no exception set yet). 0821 → in transit, waybill 1885584853, hub ETA 29 Oct.
  - Sweep: 16 late-at-vendor Needs-you cards (Hank's orders, 0659 incl.), routed to Francis. Stale Mar–Jun + 1 test card deleted; rule tightened so closed orders never retrigger.
  - Sheet bridge = server route `/api/public/hooks/vendor-sheet-sync` (edge functions blocked on this stack), cron every 2 h, $0.
  - Vendor `/vendor/shipping-list` (ZH-first, paste-from-sheet, dup-waybill guard), Handy `/vendor/inbound`, Bob `order.hub_eta`, order-page `OrderBoxFact`.
  - **Open:** typecheck errors (`sheetParser.ts`, `saveBox.ts`); `/admin/vendor-shipments` written but no route/nav; no screenshots; DHL poller not built (no key, not needed).
- **HUB-TRACK-2** `umsg_01m60t8stkef597xk3831j12ny`: picked up 08:45, still running when last checked. It covers:
  - the upgrade governor: DHL email parser, UPS transit and cost tables, `shipping_upgrade_advice`
  - Needs-you approve; Next Day = Austin only
  - the `shipping_goodwill` ledger and a $300/month budget
  - Rule: `claude/agent-ops/override-2026-10-28-shipping-upgrades-earned-not-guilt.md`.
- **HUB-TRACK-1b** `umsg_01m60v3tpne65tjrg7yz7y07h7`: queued behind HUB-TRACK-2 (it did not supersede it). It asks for:
  - a green build across 1 + 2, with no tsconfig loosening
  - the route + nav for /admin/vendor-shipments, with the Upgrades tab
  - the data fix on box 5101487613 (eta_hub 29 Oct + exception "attempted 6:23 PM ET after close, rebooked Thu 29 Oct"). Our direct SQL write was blocked by the permission check.
  - a check of the cron URL, plus confirmation that the public hook needs a shared secret (add one if not)
  - ETA tests
  - full screenshots
  - no DHL poller.
- **Hank emailed** (Gmail 1a181a23c0154ce5, ZH+EN, cc Francis). He has to answer for all 12 orders that are late and in no box: printed? which box? 0659 is urgent and should go in the Sat 31 Oct box. Also asked about the 723/753 label and the $ column. Reply due Thu 29 Oct.
- **Handy emailed** (Gmail 1a181a35c1a15dae, to Nichole, cc Suzanne + Francis).
  - DHL 5101487613 was attempted Tue 27 Oct at **6:23 PM ET**, after Handy had closed. DHL auto-rebooked it for Thu 29 Oct by end of day, and that's the earliest date its portal offers.
  - Asked Handy for their receiving hours, or a Romulus station hold.
  - Listed the 15 orders in the box, flagged the 723/753 label, and told them 0659 ships 2nd Day.
- **Pooneh PP-2026-0659:**
  - Austin's plan: ships Nov 4–6, free express (2nd Day Air), free temporary tags offered (4over has no 2.5×4 hang tag; offered 2×4 in 16pt matte, full colour, hole drilled).
  - **SENT 28 Oct (~08:55 UTC)** on Austin's instruction ("send it now, not tomorrow"), from info@ Gmail to poonehruintan@gmail.com (msg/thread `1a181b531b26f675`, subject "Your gold foil tags (PP-2026-0659): an update"). Same text as cmd 7941379f. The Ops Bus blocked it only on 36 h spacing, so it went per `override-2026-10-27-austin-initiated-sends.md`. No earlier Gmail thread with her existed; her earlier updates came through the site.
  - Logged on the order as an internal note (cmd `1b312602`, msg `3724608a`): 7941379f is superseded, do not resend.
  - Scheduled re-send `trig_01542MT1gvKsdEd9vUqk8y9Y` is **paused** (deleting it was refused by the permission check). It must stay paused. Its follow-on (start the holdover tags if she says yes) now rides on her reply → Orders Autopilot / this lane.
  - Shipping service still shows `ups_ground`. The switch to 2nd Day Air was refused for the agent (it needs a staff session) → Francis (cmd 5196d0f6, re-flagged in `1b312602`).
  - Lovable's ETA for 0659 says 9–10 Nov (low confidence), vs the Nov 4–6 we told her. Austin was told and chose to send. If Hank's answer (due Thu 29 Oct) misses Nov 6, tell her the new date the same day.
- The Hank how-to email draft (ZH+EN) is in `hank-shipping-list-howto-email.md`. **Send only after HUB-TRACK-1 is published and the page is live.**

## Pending
1. **HUB-TRACK-1b reply**: check the clean build, the screenshots, 0657's exception/29 Oct, and the hook secret.
2. Austin: publish HUB-TRACK-1 + 2 (+1b) **only after 1b reports a clean build** (hard gate).
3. Francis: set 0659 to UPS 2nd Day Air in the admin (HUB-TRACK-2 may seed this).
4. Hank's answers → update the box data, then customer dates for the 12 late orders. For 0659: check against the Nov 4–6 we promised Pooneh.
5. Pooneh yes to the tags:
   - build a 2×4 holdover file from the PR package (foil masks are in package v1), green background + flat gold tone
   - send through the 4over bridge as the end-to-end test (needs the admin "Send to production partner" panel live and Austin signed in on preview); Francis is the fallback
   - ship blind as "Peppermint"
6. After publish: send Hank the how-to email with screenshots of the live page.

## Next step
Watch for Pooneh's reply (Gmail thread 1a181b531b26f675 + order thread). Wait for HUB-TRACK-2, then the HUB-TRACK-1b reply → review the screenshots → tell Austin it's safe to publish → Hank how-to email once live.
