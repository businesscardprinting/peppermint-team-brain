# Override 24 Nov 2026 (Austin, chat, team-meeting prep): one record, two views — admin + shared vendor sheets

Austin: "The new way we're going to try to do it is what we used to do with Hank and Andy, which was a shared order spreadsheet and shared quote sheet or request for quote sheet. There should be a way to get items on there manually, but we also want to avoid the risk of unsynced or stale data. Having it as a quote request in our Lovable admin panel and on the shared quote sheet of a vendor are both very important."

1. **Every vendor quote request (RFQ) exists in both places:** as a quote request / vendor quote request in the Lovable admin, and as a row on that vendor's shared quote (RFQ) sheet (Ops Grid Quotes tab). Every live order exists in the admin and on the vendor's shared order sheet. Neither alone counts as done.
2. **The sheets are views of the same database, not copies.** Status lives in one place; the sheet and the admin show it. No side lists, private spreadsheets, or status that exists only in WhatsApp or email.
3. **Manual entry is allowed on either side** (staff or agents adding a row by hand). Whoever adds it checks it appears on the other side. A row that exists on only one side, or two sides that disagree, is a bug: report it (team: Peppermint Bugs WhatsApp group; agents: Needs you / inbox note) and fix the record the same day.
4. **Builds must guard against stale data:** any sheet sync must be two-way onto the same records, flag rows that exist on one side only, and highlight changed rows (see `areas/shared-order-sheet` decisions: changed rows orange, never stale).
5. **Agents sending an RFQ by hand from Gmail** (while `vendor.request_quote` is broken, since 19 Nov) must still log the vendor quote request in the admin so it shows on the sheet.

Status of the pieces (24 Nov): RFQ-SHEET-1 (Ops Grid Quotes tab) built, waits on Austin's publish. RFQ-FIX-0 (fix `vendor.request_quote`) written, not sent. See `claude/vendor-rfq/auto-rfq-sourcing-desk/00-status.md`. Presented to the team as house rule 1 at the 24 Nov team meeting.
