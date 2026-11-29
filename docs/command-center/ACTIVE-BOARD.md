# ACTIVE BOARD

Updated: Mon 19 Oct 2026, 08:10 Berlin (06:10 UTC). Written by the scheduled board run. Replaced each run.

**Rule for every chat:** Read this board before sending anything to Lovable; append a line to `claude/command-center/lovable-send-log-<date>.md` after you send. Side ideas, board posts and lessons go in a new file under `claude/command-center/inbox/`; never rewrite IDEAS-INBOX or MESSAGE-BOARD yourself.

## Live now
- Site 200, English pages uncached (Cloudflare DYNAMIC). Deployment `psr2.484e6fa3-3884-41e5-b015-d166b27db290` (seen unchanged 05:37Z and 06:03Z). Nothing published since at least 05:37Z.
- Publish contents cannot be verified from outside. Treat everything under "Built, publish not confirmed" as possibly NOT live until Austin confirms.
- Last Lovable edit: `32790b78` (WORDMARK-CLEAN-1), 04:19Z.

## Building in Lovable
- **EMAIL-VIPQ-RETRY-1** (Email Desk, BUILD only, no publish). Sent ~05:53Z, `main:user#00000000011795#usr:P5K23LEJ`, status accepted (running). Fix for the newline-in-subject Resend 422, plus a CR/LF guard in the shared sender. It also re-sends F6-a step 1 to 19 vip_quiet contacts through the normal gates. Edge/DB side should go live without a publish. Result due: read the reply, then log it.
- Queue behind it: nothing else sent yet today. The Monday timers below will land on a busy thread; check the send log before assuming they went in.

## Built, publish not confirmed (needs Austin's publish click)
- WORDMARK-CLEAN-1 `32790b78` (cleaned wordmark, dark/light SVGs in `public/brand/`).
- LOGO-SINGLE-MARK-1 `c70bcb9a` (re-applied after a displaced push).
- MOBILE-1, MOBILE-2, MOBILE-2b `a7da198` (Desk app; MOBILE-2b fixes the phone Orders list `customer_id` -> `user_id`).
- REVENUE-ONE-NUMBER-1 `80f86add`.
- TERMS-ORDER-1 `7acfafa5` (migration 0560 applied).
- PROFORMA-FIX-1 front end `c64dd5a1` (edge-function CORS fix is already live).
- HOLDOVER-2 `29a5018d`. CS-FILM-CONTROLS-1 (case-study film controls).
- TYPE-SYSTEM-3 / EDGE-GALLERY-16 / MOBILE-1 early commits (`aa204c81` / `9bba23d4` / `eb517b8a`) were probably swept live by the 17 Oct publishes.
- 17 Oct publishes (~20:45 and ~21:10 UTC) swept live: SMARTCARD-PRICE-1, EDGE-COLORS-16, STAFF-ASSIST-HOTFIX-1. QR-1478 chat should verify live smart-card ladders.
- Older, still awaiting publish per 14-16 Oct notes: STAFF-ASSIST-1, SHIP-UP-1, HOLDOVER-1, MAKEGOOD-1, PLAN-2/3, SMARTCARD-COST-1, SMARTCARD-GUARD-1, PRF-GUARD-1, ART-BATON-1, PREPRESS-NBP-1, STALL-CLOSE-1, TRADE-BLIND-3, CODE-JOBS-1, I18N-NATIVE-4, CS-FILM-HERO-1, CS-NUMERAI-1, REV-FIX-2, REV-B1, AI-DIRECT-3. Austin to confirm which of these are already live.

## Timers that fire today (UTC)
- 06:01 Monday resend: STAFF-ASSIST-1b, STAFF-ASSIST-2, MAKEGOOD-1, I18N-NATIVE-4. 06:03: STAFF-ASSIST-2. These have just fired or are firing; check the 19 Oct send log. MAKEGOOD-1 was double-sent by a timer on 16 Oct, so look for duplicates.
- 06:56 / 11:56 / 16:56 / 21:56 Plate Room worker (quiet runs cost almost nothing).
- 13:07 Social poster (publish_queue, Pinterest/IG/YouTube/TikTok drafts). Last run 18 Oct 13:07 succeeded.
- 14:40 Eurostampa follow-up. 10:00 RFQ PP-ACR-2026-10 (acrylic) vendor replies due.
- 12:00 Berlin: default for Skyline Registry QR-1490 ask `44adb49a` fires if Austin is silent.
- Next days: Warhol "What if No. 3" video publish Tue 20 Oct 15:28Z (Mac-bound one-shot). Capacity re-check Fri 23 Oct 07:30Z. Email Desk weekly report next Mon 26 Oct 05:47Z. Brain sync nightly 01:41Z (last run OK).
- Scheduled-task health: no failed run on any enabled task. One failed last run, already disabled: holo RFQ listener (13 Oct, usage limit reached). Scanned the 6 newest pages of the task list; older pages are disabled one-shots from 8-13 Oct.

## Waiting on Austin
1. **Publish** the built queue above (hard gate: Lovable publish is Austin-only).
2. **VAPID secrets** via the secure form so the Desk app can push; then install Desk on his iPhone and test MOBILE-1/2/2b.
3. **Skyline Registry QR-1490**: per-card tracked mailing quoted at US $9, UK/NL/DE $24, AU $26; site metal ladder is under 2x landed. Ask `44adb49a`, default today 12:00 Berlin. Site fix needs his publish.
4. **QR-1478 PVC NFC**: $149 at-25 tier is below landed cost. Pick Option A (floor ladder) or B (cheaper small-run maker) in `claude/quotes/qr-2026-1478-cliniqlmd-00-status.md`.
5. **QR-1450**: 17 edge colours vs 6 on the product page, and a 2.0x rush floor exception, both need yes/no.
6. **CALIPER-1** enforce mode (about $0.13 per re-roll) vs staying in log mode.
7. **TEXT-CHECK-2**: pick the fix. 31 proof-check failures in a row since 14 Oct 01:02Z, so the "Text check failed" badge means the check never ran.
8. **Pricing calibration**: raised foil and raised spot UV ladders double from 500 to 1,000; pricing rules are Austin's. 21 quotes had no POSTURE line (15 bulk-stamped).
9. **QR-1444 Spirit of America**: quote via JLC Print direct (new vendor, his call); 250 and 100 tiers sit under the 2x floor, steer to 1,000.
10. **Tangible spin-off** domain registration (money gate); lead pick presswright.ai. **Card Fan Study** verdict: https://claude.ai/artifact/HbGQgynZdBrQ1es2DiQy7i. **Voice v3** skill: save from the cards.
11. **Print.com lane**: payment terms, VAT ID, markup ladder, return address, test order; add `PRINTCOM_API_KEY` as a Lovable secret.
12. Housekeeping/cost items from 13-16 Oct still shown open in the notes (confirm done or drop): switch off Kismet and Rent-a-Trainer listeners, AGENT-WAKE-2 secrets, BUNDLE-PICK-1 (Stripe), COMMS-GUARD-1 deploy, WA-INGEST-1, I18N-NATIVE-5 legal address, TEMPLATES-1, the China/SG/HK WAF yes/no, review system re-enable after REV-FIX-2/REV-B1 are live.
13. Close QR-1424 as merged (duplicate of QR-1487 / PP-2026-0857, Royal Lahaina PO, Net 30).

## Clashes and risks
- **Project size**: 1,866,589 of 2,000,000 bytes after today's fold (133 KB headroom). MESSAGE-BOARD is 460 KB and IDEAS-INBOX 275 KB, the two biggest docs. Housekeeper should archive folded content to Drive, or the next fold will hit the cap.
- **Missing table**: `public.terms_acceptances` does not exist. TERMS-ACCEPT-1's front end is live, so every admin quote page 404s. The Terms chat must confirm the fix.
- **Pushes vs Lovable**: never push to peppermint main while a Lovable run is in flight (the 18 Oct `b49319f` push was displaced then restored).
- **Gemini 2.5 Flash** is retired on Lovable's built-in AI from today. AI-DIRECT-3 moved 12 routes to our own keys; check `ai_routes` for 404s (28 Google direct 404s seen 15 Oct) and the Studio brain, quality checks and price estimates.
- **Quote Autopilot** missed runs (18 Oct 15:24 about 1 h late; 23:24 never fired, trigger `trig_01DVsFHELVtc8dbeVP5i6d2f`; QR-1492 waited ~6 h). Its prompt is stale ("Hourly run"). Closer handoffs sit if it skips.
- **AI-TAG-OFF-1 not live**: the Ops Bus fine-print gate still blocks sends without "Assisted by AI"; agents keep the line.
- **Vendor path**: `notify-vendor-quote` 401 still open (VRFQ-AUTH-FIX-1 pending). Agent upload tickets refuse .zip, which blocks vendor packages. Hank VQR-2026-0176 unanswered.
- **DATA-LAYER-1** not populated or published: the 4over price book is empty (SoundToys PP-2026-0858). Recheck after the next publish.
- **Firewall flags**: "Chenhui · 174M" shows in the foil modal; `/foil/chenhui` slugs are public. Keep vendor names out of anything customer-facing.
- **Pricing runbook**: step 3 regex `{0,400}` fails in Postgres (limit 255).
- **Customers waiting**: PP-2026-0855 (BTaktik) print package still a draft; QR-1492 Pascale and QR-1493 Seth @ ThinkWire Labs (created by SQL from kit order PP-2026-0856 files) need the Closer; Fischer chargeback PP-2026-0681 evidence due 31 Oct.
- **Unverified**: admin phone screens (no staff login for Lovable); 48 pre-existing failing tests in the repo; Higgsfield swaps nano_banana_2 for nano_banana_pro requests and refuses customer uploads in unattended runs.
- TikTok dbl-1 post (6ad3be3fae173d6e00cbcd28) went out 18 Oct 13:00Z; the live check was not recorded. Verify with list_posts.

## Workstreams
- **Brand and logo**: WORDMARK-CLEAN-1 and LOGO-SINGLE-MARK-1 built; type system (`claude/brand/type-system/00-status.md`) waits on publish.
- **Mobile Desk app**: MOBILE-1/2/2b built; blocked on VAPID secrets, publish and the iPhone test (`claude/mobile-pwa/00-status.md`).
- **Orders and terms**: TERMS-ORDER-1 built (14:10Z sweep should convert AR case `548f71df`); TERMS-ACCEPT-1 table missing; PO-terms orders (QR-1487 -> PP-2026-0857); PROFORMA-FIX-1 front end waits.
- **Quotes**: QR-1477 Katie (renders sent; Tuesday booking rule in `override-2026-10-17-tuesday-calls.md`, still to fold into standing-overrides); QR-1478, QR-1484 Palestine Store (German number rule `override-2026-10-18-eu-customers-german-number.md`), QR-1490, QR-1492, QR-1493, QR-1450, QR-1444.
- **Studio v3**: WED-REFINE-STUCK-1 `9852f4c1` and CALIPER-1 `efa47e8c` live; edge function has about 0 upload headroom.
- **Vendor API and sourcing**: Print.com lane open and verified read-only; ORDER-BRIDGE-1 prompt drafted (`claude/vendor-api/lovable-prompt-ORDER-BRIDGE-1.md`); RFQ PP-ACR-2026-10 replies due today; Printer Atlas research parked.
- **Pricing**: calibration run done, POSTURE backfill and ladder fixes pending Austin.
- **Email program**: EMAIL-VIPQ-RETRY-1 building; weekly report ran 05:48Z; review system paused until REV-FIX-2/REV-B1 are live.
- **AI cost and routing**: scheduled-task cuts took about 225 -> 84 runs/day (about $678 -> $229/day); own provider keys first.
- **Social and content**: daily poster 13:07Z; jodo-1 series Sun 25 Oct; Warhol reel Tue 20 Oct; TikTok via Buffer.
- **Tangible and Voice**: tangible domains (waiting on Austin); SIGN-AS-TEAM-1 prompt ready (`claude/voice/lovable-prompt-SIGN-AS-TEAM-1.md`).
- **Inbox fold**: 131 notes from 13-19 Oct folded verbatim into IDEAS-INBOX and MESSAGE-BOARD at 06:00Z and deleted; the inbox is empty. Newest posts are at the top of MESSAGE-BOARD.
