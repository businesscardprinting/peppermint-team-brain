# Incident: Francis blocked on the order page (internal notes, print-file upload, vendor submission) · 13 Oct 2026

Owner: Cowork (Austin chat). Status: **all three fixes live (gate 14:28 UTC; uploads + notes with Austin's 15:28 UTC publish, build `mv6u53u5`). Waiting on Francis's confirmation.**

## Update 16:16 UTC: published
- Live build `mv6u53u5` = 15:28 UTC, after FRANCIS-UNBLOCK-1 finished (~14:42), so it carries TEAM-NOTES-FIX-1, the uploader rename and the note-attachment privacy fix.
- Francis emailed 16:16 UTC (thread `1a13335d257302f2`, msg `1a1360cda90fe48a`): uploads + "Team · internal notes" live; asked him to upload the 0739 PR files and confirm.

## Update 14:45 UTC: FRANCIS-UNBLOCK-1 (PP-2026-0739, Dianna & Derek)
Francis reported three blockers at 15:26–15:33 Berlin: (1) "Failed to send to production · refused: $1651.50 of $1835.00 required paid", (2) print-file upload "0 files added" with every file rejected for its name, (3) still can't add internal notes or attach the PR files to them.
- **(1) Cause:** older discounted orders (before ~4 Oct) store the gross total with no discount recorded, while Stripe charged the discounted price (0739: 10% quote discount). `order_payment_gate` compared payment to the gross total. **Fixed live** (migration 0471, gate subtracts the linked quote's discount, ±1 cent). Verified: 0739 `can_submit: true`; genuinely short orders still refused. No stored totals changed.
- **(2) Cause:** the print-file uploader rejected any file not already named like `PP-…_FRONT_1-FOIL_v01.pdf` (hint hard-coded FOIL on a letterpress job). **Fixed:** files are never rejected on name; staff get a rename row with a suggested PR name using the order's real process; originals kept; PDF/SVG/AI/EPS/TIFF/PSD/PNG/JPG + zips accepted.
- **(3)** TEAM-NOTES-FIX-1 confirmed intact (it was never published, which is why Francis still couldn't use it). Tab renamed "Team · internal notes"; multi-file attach + @mentions.
- **Firewall bug found and fixed:** files attached to internal notes were filed as `customer_art` with the customer id, so they **showed on the customer's own Files page**. Now `staff_note_attachment`, staff-only. Existing rows filed the old way were not reported as re-classified; still to check.
- Lovable: `umsg_01m4tszcfyfsx9qg3k5c83h34n`, commit `7868c82d`, 13.3 credits, full build + 46 tests pass.
- Francis emailed 14:28 UTC (msg `1a135aa6808c33dd`): submit works now; hold uploads until publish.

### Older discounted orders (gap = quote discount; records unchanged, Austin's call)
PP-2026-0739 ($1,835 / paid $1,651.50), 0732 ($795 / $715.50), 0659 ($425 / $382.50), 0648 ($665 / $598.50), 0567 ($929 / $836.10), all 10%. Still refused for other reasons: **0589** ($12.25 of $585, real underpayment), **0813** and **0751** (~10% short, no quote; likely a coupon code; worth a look).

## Pending
- [x] Austin: publish (15:28 UTC).
- [x] Email Francis that uploads + notes are live (16:16 UTC).
- [ ] Francis confirms the 0739 PR files uploaded and the order went to the vendor.
- [ ] Check whether any existing note attachments (filed before the publish) are still visible on customer Files pages; re-file if so.
- [ ] Austin decision: correct stored totals on the 5 older discounted orders (default if silent: leave; the gate handles them).

## Earlier (06:00 UTC) diagnosis, kept for history
- Since the 12 Oct publish, HUB-2's Customer tab hides internal notes but the "Internal note" checkbox stayed on the Customer composer; notes saved but vanished with no toast (0660 posted 3×). Workaround: Team tab.
- Admin order pages signed message files from the empty `chat-attachments` bucket (files are in `quote-attachments`); previews broken since ≥9 Oct. In TEAM-NOTES-FIX-1.
- Handed off: PP-2026-0645 (factory reply pasted verbatim to Holly) and PP-2026-0660 (proof vs quote promise) to Orders Autopilot.
