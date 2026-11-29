# PP-2026-0877: comp backup cards for PP-2026-0858 (Daniel @ Soundtoys): status

Owner: Cowork (Austin chat, Wed 21 Oct 2026 ~14:00 UTC). This is the **first 4over API test order**. Francis does NOT key it by hand (internal notes on 0877 `709a7605` and 0858 `70e8f9c5`).

## Why
The main 0858 run (14 names, black foil + deboss, neon edges) can't make the Oct 30–31 conference. Austin: comp backup cards for the two conference names, and use them to test ordering through the 4over API. Comp = $0 order, recorded as a marketing expense (`orders.comp_reason`).

## What exists (21 Oct)
- Child order **PP-2026-0877** (`43400ee7-b489-4bd5-9f36-a66eaedcf594`), made with `holdover_comp` (staff, "Austin (via Cowork)"), $0, status awaiting_art. Two sets: **Walker Allen**, **Maggie Bombard**. 100 each, 20pt soft touch, 4/4 + raised clear gloss spot UV on the logo both sides, square corners. Ships to the 0858 address (Daniel, Burlington VT).
- Spec Austin set: Ground only if it lands by **Oct 28–29**, otherwise 2nd Day Air.
- Print files v01 attached to 0877 (agent upload tickets, `messages/order-43400ee7-…/`), built from the approved 0858 plates v01:
  - `PP-2026-0877_FRONT_CMYK_v01.pdf` (shared front): rich black flood C60 M50 Y40 K100 with the icon in K100 tone.
  - `PP-2026-0877_BACK_CMYK_WALKER-ALLEN_v01.pdf` and `PP-2026-0877_BACK_CMYK_MAGGIE-BOMBARD_v01.pdf`: the same flood, logo + wordmark in K100 tone, reversed name/email from the approved plate (white pixels identical to the plate), and a 0.25 pt K-only choke around the reversed type so the CMY stays off the 7 pt email.
  - `PP-2026-0877_FRONT_SPOT-UV-MASK_v01.pdf` and `PP-2026-0877_BACK_SPOT-UV-MASK_v01.pdf`: 100K = raised gloss. They register with the logo (same bbox at 300 dpi).
  - `PP-2026-0877_HOLDOVER_proof_v01.jpg`: a front + back preview.
  - All five PDFs are 3.625 × 2.125 in (1/16 in bleed = 4over spec), TrimBox 3.5 × 2, vector, no fonts, no images. Text sits more than 1/8 in inside trim.
- Changes from the approved art: foil + deboss became a tonal print + raised gloss; the neon edges and rounded corners were dropped (this is the backup spec Daniel was offered at $275 on 19 Oct, now free).
- Nothing has been sent to Daniel. Austin owns that thread and decides when to tell him.

## 4over API state
- Austin added `FOUROVER_PUBLIC_KEY` / `FOUROVER_PRIVATE_KEY` in Lovable Secrets (names verified).
- VENDOR-KEYS-CHECK-1 (commit `3a9147f0`): Lovable's preview server sees both keys, and a signed read-only ping to 4over returned **HTTP 200**. The keys work.
- The cron host (`project--…lovable.app`) still ran old code at 14:09 UTC, so the nightly catalog sync and the 2-hourly poll keep skipping until that host rebuilds or Austin publishes.
- The order bridge's quote / upload / submit actions run from the admin "Send to production partner" panel, not the public cron route. The preview admin (`id-preview--…/admin/orders/PP-2026-0877`) needs Austin signed in on that domain. The built-in browser landed on the login page.

## Next
1. **Austin:** sign in once on the preview admin in the built-in browser. Agents can't enter passwords.
2. **Agent:** open "Send to production partner" on 0877 and get a live **quote only** (cost, Ground vs 2nd Day, in-hand dates). Show Austin the number and the dates.
3. **On Austin's go:** upload the files + preflight, then submit (real card, under the $300/job cap). Log the vendor job id on 0877. If 4over holds it for a proof approval, Austin approves it in the 4over account.
4. **Fallback if the panel isn't on the preview or fails:** Francis keys 0877 by hand from the attached files, and we log what broke.
5. Designer check: these files have no Review Desk row. Aurora or Tom can glance at the preview jpg before submit.
