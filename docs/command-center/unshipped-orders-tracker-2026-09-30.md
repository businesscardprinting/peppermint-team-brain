# STUB: moved to Google Drive (housekeeper, 12 Oct 2026 04:46 UTC run)

**Drive:** `command-center__unshipped-orders-tracker-2026-09-30.md`, id `1aPxWx3EpiiC--hYMjdMhKI6HZDeGd_pa`, folder "06 research, plans and status (closed)" (1Boo9rQYrEC-P6CISirqBri-AFtP-LS17). 10,921 bytes, md5-verified.

**What it was:** one-time watch list of the 49 pre-1 Oct orders still unshipped on 30 Sep (Austin: every order stays watched until it ships), ticked by Order Concierge runs 01–09. Last run 09 on 6 Oct; not updated since (STALL-1 / the bat signal and the Concierge now cover late orders). Red band: point-in-time tracker older than 3 days.

**Open at last update (6 Oct, 27 of 49), re-check in the admin before acting:**
- Shipped per July tracking but reprint pending: 0303 (remaining sets), 0339 (Heather never given reprint DHL 6354518122), 0542 (4over reprint).
- Past promised date, no shipment: **0595 (MAYDAY, formal complaint)**, RPP-0401, 0599, 0606, 0482, 0610, 0625, 0627.
- No vendor assigned: 0465, 0472, 0545, RPP-0416, 0602, 0716 (Next Day Air paid), 0723 (Hank unacknowledged).
- Customers waiting: 0635 refund ($469.80 approved), RPP-0073-2 Julia Fulk (disputed "delivered").
- Spec/physics: 0529, 0597, 0675, 0649, RPP-0539, 0642/0684 (rulebook C-03), 0732 (rename "Gilded/Foil Edge").
- Due 1–12 Oct, re-check: 0661, RPP-0464, 0634 (CLF), 0663; re-open 0591/0622/0638/0642/RPP-0398/RPP-0310 if their confirmed windows slip.
- Lesson kept: hourly `recheck_operational_alerts()` auto-resolves late reds once any vendor is assigned, so they vanish ~1 h after each run.

**Restore:** Google Drive `download_file_content` with the id above (base64), decode, `project_write` back to this path. Row: `claude/housekeeping/index-2026-10-12.md` (Run 04:46).
