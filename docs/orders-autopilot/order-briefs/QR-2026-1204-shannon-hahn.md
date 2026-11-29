# Order brief: QR-2026-1204 · Shannon Hahn @ S&R Business Solutions Inc.

Moved here on 2026-10-05 from the retired per-quote watcher task (Austin: one sweeping motion for all quotes, no individual watchers). The **Orders Autopilot** follows this brief when this quote is paid. Until then the **Quote Autopilot** owns the quote thread.

- Quote: QR-2026-1204, `quote_requests.id = 1fdf85ef-ede5-4020-8ab1-aee599e85851`. Admin: https://www.printpeppermint.com/admin/quotes/QR-2026-1204
- Customer: Shannon Hahn (shannonreyna@yahoo.com). Tier: high-priority close.
- State on 2026-10-05: `quoted`, unpaid. She opened Stripe checkout on 2026-10-02 at 16:54 UTC for 500 cards / $745. The session expired unpaid at 17:24 UTC. A payment reminder went out at 17:33 UTC (msg 6def5f5a).

## Spec (paid option is the source of truth)
- BUNDLE mode, one option, design included in the print price. Custom shop, 3.5 × 2 in landscape, 32pt true black duplex, gold hot foil on both sides, gold foil edges, SQUARE corners (she accepted). 250 = $645 / 500 = $745.
- She asked on Sep 30 whether the card is thick enough not to bend. We said 32pt, with 48pt available on request. If she paid for 48pt, use that.

## Logo: ORIGINAL SR monogram
- The picture she sent is a Shutterstock stock logo (asset 2398321685). Match its style and feel only. **Never trace, copy or closely replicate it.**
- Draw an original interlocking "S R" monogram: elegant, high-contrast serif (Didone/Bodoni feel), optionally inside loose overlapping rings that echo her Studio render.
- Make it one colour and foil-friendly: no stroke under about 0.25 mm at about 18 mm wide.
- Recraft drafts, then the AI vector engine (`claude/art-director/pp_run.py`, process "foil", width_mm 18). Fix or regenerate any FAIL.

## Layout (from her locked Studio render, concept 57b8054a v5)
Render: https://pexqdvjkvkjgivtauffe.supabase.co/storage/v1/object/public/ai-visualizer/sessions/8cedabe6-5b55-4d1e-906a-b1ce833ae2c0/gold-foil-48pt-black-business-card-s-r-solutions-inc-v5-c1.png

- **FRONT:** SR monogram on the left. "Shannon Hahn" on the right in a light, widely letterspaced geometric sans, vertically centred.
- **BACK:** "S&R Business Solutions Inc." centred on one line, with the contact lines stacked and centred below. She said the back layout is right, but she wants her SR company logo in place of the SH mark.
- **Contact details** (her email of 2026-10-02, 15:32 UTC). These replace the old Dallas details; if a newer message changes any of them, the newest wins:
  - 6275 W Plano Pkwy Suite 501
  - Plano, TX 75093
  - [phone removed]
  - Shannon.srbs@icloud.com
- Gold foil is one spot plate (FOIL-GOLD) on true black. Outline all type. Foil type must be at or above the pp_minsize minimum (house floor: 6 pt foil type, 0.5 pt rules). 0.125 in bleed, 0.125 in safe.

## Austin's instruction (2026-10-02)
"Once she pays, pick up where we left off on proofing, add her address and other info to the back, send her an updated proof. Build the vector file with our AI vector engine."

- Proof v1 goes out without asking Austin. It must pass the Pressman check first: a letter-by-letter diff of name, company, address, phone and email against her 2026-10-02 message, plus the foil minimums.
- In the proof message, tell her the SR monogram is drawn original for her, in the gold style she liked. Ask her to check every character of the back.
- If the monogram isn't convincing, or the Pressman check fails and can't be fixed, don't send. Push Austin instead.
- Never use the Shutterstock mark. Never send vector source files (source-files policy).
