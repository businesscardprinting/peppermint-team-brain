# Peppermint Ops Grid (our own order spreadsheet) · 00-status

Updated 6 Nov 2026 (Handy chat). Brief: `claude/ops-sheet/kickoff.md`.

## Decision so far (Austin, 6 Nov)
- **Build our own grid.** The Google Sheet stays for Handy for now, because it works. Our own grid is the long-term tool for staff, the hub and every Asian press vendor (Hank first), so less of the work runs through WhatsApp.
- **Prototype first, Lovable build after we talk.** Austin wants both the Google Sheet and the prototype ready to show Suzanne at next week's meeting. Austin decides; Suzanne can keep Google Sheets if she prefers.
- **Trigger:** the sheet's proof thumbnail is too small to check a box against. The warehouse needs a big, zoomable proof and a way to check the box against it.

## Shipped
- **Prototype v1:** claude.ai/artifact/EBnu94WiATr4D9niomUXcr. Example data only. Roles: Peppermint / Hub / Press (Hank, EN + 中文). It includes:
  - a proof lightbox (zoom, drag, front/back, next order) and a hover peek;
  - a pack-check tick-list built from the spec ("Matches" → Packed; "Something's off" → hold + photo + pinned note);
  - role-based columns and rows (the hub sees no prices, costs or vendor; the press sees only its jobs and no customers);
  - locked cells that say who can edit them;
  - blue "changed since you looked" dots, and "Read first" pinned notes in the row and the lightbox;
  - dates per leg with confidence, red when after needed-by;
  - mark received with a carton count (a short delivery auto-pins a note to staff);
  - spreadsheet keys (arrows, Enter, paste tracking, undo), saved views per role, a column chooser, compact mode, bulk actions;
  - a phone card view;
  - a Sample stock tab with weeks left;
  - an order drawer (overview / notes with audience / history), and a 13-item "Why this beats the sheet" tour.

## Pending
- Walk Austin through it and capture his changes.
- Then write the Lovable build spec: permissions enforced server-side, an audit log, a vendor login, and the hub view reading live `orders` / `vendor_shipments` / `shipments`.
- Open questions from the kickoff: does Hank get a portal login or a daily Excel? Should the hub see the event date or only "needed by"? Who marks shipped?
- Austin wants to schedule the build for the morning window (06–12 UTC) once he's approved it.
