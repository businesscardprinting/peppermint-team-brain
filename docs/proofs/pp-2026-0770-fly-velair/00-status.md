# PP-2026-0770 · Fly Velair (Max Troha / Grayson Potter @ The Production House) · 00-status

**Order:** 4 names (Grayson Potter, Greg White, Jayden Lopez, Skylar Thomas), 250 each = 1,000 cards, **$1,695**, paid 13:33 UTC on 6 Oct. Converted from QR-2026-1242 (the pre-payment layout is in `claude/proofs/qr-2026-1242-fly-velair/`, archived to Drive).
**Build:** 3.5 x 2 in, 100% cotton soft ivory, duplexed. Front (same on all 4): the V logo in hot foil Matte Gold 171M plus a registered deboss from one combination die. Back, per name: name and contact line in letterpress PANTONE Black 7 U (charcoal); rule and title in 171M foil.
**People:** Max Troha (max@productionhouseco.com, account owner; the profile name says "Grayson Potter"). Grayson Potter (grayson@flyvelair.com) = order CC + customer default CC since 7 Oct.
**Owner now:** the Orders Autopilot. **Stage: approved → at vendor (Hank Team), waiting on the vendor ack.** Ship window given: Fri Oct 30 to Thu Nov 5.

## 7 Oct: Grayson CC fix (Cowork, Austin)
- **Max texted 17:43 UTC (Google Voice):** "Can we make sure Grayson is receiving the order update emails? He's still not getting those."
- **Cause:** run 84 (6 Oct) minted a collaborator grant for grayson@flyvelair.com (grant `3504e005`, open_count 0) and told Max "done", but never added an `object_cc_contacts` row, so no copies went out. Address is from Max's own email (msg `53a86fb7`).
- **Fixed 18:20 UTC:** grayson@ added as order CC + customer default CC (future quotes/orders copy him automatically). Catch-up sent to Max + Grayson (cmd `e7a1fe93`, msg `8c0dff25`: v1 approved, in production, ship window Oct 30 to Nov 5). `email_send_log`: `access-grant-copy` → grayson@ **sent**. Inbox note `4b02f721` (all agents). Hold claimed and released.
- Max's Google Voice text has no GV reply; the email covers it.
- Platform fixes queued in Lovable (build only): **CC-1** (one people system + customer-facing "Loop someone in"), **PRICE-BRIDGE-1** (the self-serve vs custom-quote price gap Max hit on 1 Oct). Send log: `claude/command-center/lovable-send-log-2026-10-07-cc.md`.

## Shipped 6 Oct
- **Proof v1 sent 14:33 UTC** (Cowork, white-glove, at Austin's request): cmd `31a1e832`, customer message `b1d20075`, proof `f09353cd`, Review Desk `44ea9333` (after_send, due 7 Oct 14:33). Three pages, flattened raster: p1 customer page; p2 print separations plus a "what we changed" section shown enlarged; p3 the Production Key.
- **PR package v01:** internal note `ae889c5c` (cmd `18a2de66`) with all 10 plates and 5 master SVGs.
  - `FRONT_3-HF-CH-171M`, `FRONT_4-DEBOSS` (pixel-identical to the foil plate)
  - `BACK_2-LP-PMS-BLACK7U_<Name>` ×4, `BACK_3-HF-CH-171M_<Name>` ×4
  - All plates: K100, DeviceCMYK, 261×153 pt, TrimBox 1/16 in, no fonts or images.
- **Approved 14:54 UTC** by button (Grayson Potter, max@productionhouseco.com). Gold stays the default **Matte Gold 171M** (no change asked).
- **Assigned to Hank Team ~15:00 UTC** by the Orders Autopilot (run 83), same run as the approval: assignment `53a6c797`, production message `71faf71d` (spec block + all 10 plates + 5 SVGs + approved proof). Internal note `0262ff2f`. Max confirmed on the thread (msg `2e417928`: about 3 to 4 weeks, window when on press).
- **Vector work:**
  - **Front:** Max's own SVG logo, **not rebuilt**. Scaled to his layout size, 43.7 mm. Press fixes only: lower wing ~0.58 → ~0.68 mm; the two plane slits (0.44 and 0.50 mm) plus mouths opened to ~0.65 mm. IoU vs his SVG 0.99.
  - **Backs:** rebuilt from his 600 dpi PNGs as outlined vector type (Cormorant Garamond 500 and Jost).
- **Press changes, shown to Max:** title 5.7 → 7 pt; rule 0.48 pt → 0.62 mm; contact line 7.2 pt Light → 8 pt Regular; Skylar's name aligned with the others.
- **Pressman (separate subagent):** R1 FAIL (logo 5.5% small, slit trim shaved the plane edge, p3 overlap/internal wording) → fixed; R2 PASS WITH FIXES (slit mouths pinched) → fixed, 0 closed pockets at 0.62 mm. Text checked letter for letter.

## Pending
- **Vendor ack:** Hank is on the National Day holiday, back Thu 8 Oct. Francis watches the 24 h ack from Thursday.
- **Vendor asked to confirm:** shallow deboss on the ~0.65 mm slits (under the 1 mm guide); light letterpress impression on the ~0.09 mm name hairlines (his typeface, kept).
- **Review Desk:** Tom grades review `44ea9333` within 24 h. Coaching only.
- Never answered on the quote: in-hand date. The order says no hard date.

## Lessons (rule candidates; Austin approves rules)
1. **Scale a customer logo by its drawn-art bounds, never by the SVG viewBox.** The viewBox was 6% wider than the art, so v1 came out 5.5% small. The 2 Oct layout carried the same error.
2. **Slit/gap opening for foil:** cut a channel along the slit's own skeleton (pruned 0.35 mm from the mouth), then carry it 0.3 mm straight through the mouth. A uniform buffer shaves neighbouring edges. Stopping short of the mouth leaves a pinch the foil can bridge.
3. **Name hairlines in high-contrast serifs** (~0.09 mm) don't change with weight (500/600/700 all measure the same), so the only fix is a stroke spread. When it's the customer's own face, keep it as RISK with a light-impression note.
4. The upload tickets refuse zip and plain text, so the build scripts weren't attached to the order. The masters and `logo_fixed.json` geometry live in the order's files.
5. **Adding a person = access grant AND CC row** (now a standing override, 7 Oct). A grant alone emails nobody.

## Files / ids
- Customer sources: `quote-attachments/40f74937-3869-4ac1-81c4-7b58e5fcfde9/1790883493429-0qgc7h.svg` (logo), `…20kjcb.png` (front flat), `…vfetaq.png` (Grayson), `…8vlwqv.png` (Greg), `…yzuwdd.png` (Jayden). Skylar's back is on quote message 1c34606a (1 Oct, 22:07).
- Agent Journal: 5 steps under run_key "2026-10-06T13:46Z cowork"; 1 step under "2026-10-06T14:54Z orders-autopilot".
