# Override · 16 Nov 2026 · Ops Grid: access, agreements, language, money columns, look

Source: Austin in the Cowork Handy/vendor-sheets chat, Mon 16 Nov 2026 (~13:20–14:15 UTC). These rules win over GRID-1's onboarding design and the GRID-3 draft.

## 1. No first-login gate for vendors
- Vendors and Handy go straight into their sheet. No company, legal, bank or agreement form blocks access.
  - Austin: "I don't need this first time they log in: legal, blah, blah. Don't block access. I want them to be able to dump right into the sheet now and start using it."
- Company details (legal name, bank) are optional, in a drawer.
- Applied live at ~13:22 UTC and recorded by GRID-2c.

## 2. Partner agreement lives inside the shared order sheet
- **What:** the NDA, non-compete and IP agreement between Print Peppermint (Austin Terrill) and each vendor.
- **How:** generated on the fly in the sheet. The vendor downloads it, signs it and re-uploads it. Reminders stop the moment it's on file.
- **Never** blocks access.
- **Reminders:** a dismissible strip in the sheet, plus at most one email a week.
- **On file:**
  - Handy: signed by Suzanne Canu, returned 11 Nov 2026 (Gmail `1a1cb8881640ae30`).
  - Hank: Austin has the signed copy; the file still needs to come from him. Exempt from reminders until 31 Dec 2026.
- Others, Bogdan / Luxury Cards included: not signed yet. They get access anyway.

## 3. Language toggle for every external user
- Each vendor can switch the sheet between their own language and English with one tap, to double-check machine translation.
- This doesn't change the company locale.

## 4. Whole Peppermint team has access
- Bailey, Francis, Tom and Aurora use `/admin/ops-grid` with their admin logins.
- The nav item must show for every staff role, designers included.
- Team how-to email sent 16 Nov (Gmail `1a1e48a463a6e8bb`).

## 5. Money columns: OWNER ONLY
- Sale price, order total, revenue and margin are visible to **Austin (owner) only**.
- Not "owner/admin": Francis holds the `admin` role, and the 8 Nov rule bars sale prices for staff and contractors.
- Vendor cost may show to staff.

## 6. Holidays baked in (HOLIDAY-1)
- The grid knows each year's US, Chinese and European holidays plus factory closures (Chinese New Year).
- It shifts finish-by targets earlier and warns early.
- Spec: `claude/ops-sheet/HOLIDAY-1-spec.md`.

## 7. The grid may break the site style guide
- Austin: "I really don't mind if this panel breaks the style guide."
- The Ops Grid uses its own scoped visual system copied from the Claude prototype v1 (https://claude.ai/artifact/EBnu94WiATr4D9niomUXcr):
  - colour-coded status pills and stage groups;
  - proof thumbnails with hover peek;
  - confidence dots;
  - flags;
  - Figtree + IBM Plex Mono.
- **Colour organisation is a requirement, not polish.**
- Handover pattern for prototype → Lovable: attach the prototype HTML itself as the design spec, plus reference renders and screenshots of the live bugs, and require side-by-side frames (GRID-UI-1, `umsg_01m7jbdx25fxh97358pz0qpb3r`).
