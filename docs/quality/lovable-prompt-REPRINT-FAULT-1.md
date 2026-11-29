# REPRINT-FAULT-1 + CONTRAST-CHECK-1

BUILD only, do not publish (Austin publishes). Additive migrations only. No new cron. AI: none for part A; part B is deterministic code (no model calls).

Rules: `claude/agent-ops/override-2026-11-05-reprint-fault-and-whoops.md` and `claude/agent-ops/override-2026-11-05-contrast-check.md`.

## Prompt (send as is)

# REPRINT-FAULT-1 + CONTRAST-CHECK-1

BUILD only, do not publish (Austin publishes). Additive migrations only, no new cron, no AI model calls.

## Part A · REPRINT-FAULT-1: no free reprint without a fault verdict; whoops = 40% off

Austin's rule (5 Nov): a quality issue does not mean a free reprint. Free only when it's our fault or the vendor's, or Austin grants an exception (high-profile client, multi-part program). When it's clearly the customer's fault (they approved a proof with their typo or wrong phone, changed their mind after approval), the reprint is a new paid order at 40% off ("whoops discount", customer pays 60%). The reprint tool already has `order_reprint_facts.attribution` and a `price_preset` (`free`, `whoops_40` exist). Today 52 of 60 reprints have no attribution.

1. **Create Reprint (admin + Ops Bus `order.create_reprint` if it exists, else add it):** fault verdict is required: `customer` | `ours` | `vendor` | `shared` | `undetermined`, plus a one-line `reason` (evidence). Map to price: customer → `whoops_40` (60% of what the customer paid for the reprinted items, standard shipping); ours / vendor → `free`; shared / undetermined → `pending_owner` (no price, a Needs-you card for Austin with the order, reason and a suggested price; reprint stays unreleased until he picks).
2. **Free on a customer-fault verdict = owner exception:** allowed only for the owner role, with an `exception_reason` (e.g. VIP, multi-part). Staff and agents can't.
3. **Whoops orders:** create the RPP with the 60% amount, send the customer the normal invoice/pay link email, and block vendor release / package publish until paid (reuse the existing payment gate). Show "Whoops reprint · 40% off · unpaid/paid" on the order page.
4. **Agent guard (Ops Bus lint on customer messages for orders with an open quality case or reprint):** block "no charge", "free reprint", "at no cost", "on us" and any reprint price unless `order_reprint_facts.attribution` is set and consistent (free words need ours/vendor or an owner exception; a whoops price needs customer). Block reason in plain words. Humans get a warning, not a block.
5. **Backfill report only (no writes):** list the 52 reprints with no attribution so staff can fill them.
6. **Order page:** the reprint card shows verdict, reason, who set it, price preset.

## Part B · CONTRAST-CHECK-1: catch low-contrast colour combinations before press

Case: PP-2026-0860, a tone-on-tone business name (C44 M84 Y44 K65 on a C44 M89 Y29 K97 flood, soft-touch) looked fine on screen and was near invisible in print. Austin: catch these before press, tell the customer, or adjust slightly and say so; intentional subtlety only with an explicit yes.

1. **Deterministic check on every `proof.upload` and plate registration:** for each text object and logo in the master SVG/plates, take its fill and the fill/raster directly behind it. Convert CMYK to Lab (simple ICC-free approximation is fine, e.g. GRACoL-style formula), apply a finish/stock darkening adjustment (soft-touch and matte lam: darken dark tones; uncoated and dyed stock: lower chroma and lightness; numbers in a small editable table `contrast_finish_factors`), then compute the luminance contrast ratio and ΔE.
2. **Thresholds** (store in settings): body/contact text red < 3:1, amber 3–4.5:1; names, logos, type ≥ 14 pt red < 2:1, amber 2–3:1. Skip foil, emboss, deboss, blind layers (judged by their own physics).
3. **Output:** write `🌗 Contrast check: ok | amber | red · <element> <ratio> · <suggestion>` as an internal note (like the `🔤 Text check` line) and a `contrast_check` jsonb on the review. Red: Review Desk card shows a red chip; the Ops Bus blocks the customer proof send unless the proof message includes the adjustment line or the thread has a recorded customer "keep it faint" choice (`proofs.contrast_ack`). Amber: chip + warning only.
4. **Suggestion:** for red/amber, compute the nearest colour in the same hue family that clears the threshold (lightness shift only) and show it as CMYK.
5. **Quote stage:** run the same check on quote renders' spec when options mention tone-on-tone or dark-on-dark; add an amber note to the quote internal notes.
6. Tests: the 0860 v02 values come out red; v03 (name lifted, check the stored FRONT_1-CMYK_v03) comes out ok or amber; black text on white is ok; foil layers skipped.

**Don't:** call any AI model; change existing text-check logic; touch the customer portal UI beyond showing the proof as usual.

**Report back:** migrations, files, where the checks run, test results, and the 0860 v02/v03 contrast numbers.
