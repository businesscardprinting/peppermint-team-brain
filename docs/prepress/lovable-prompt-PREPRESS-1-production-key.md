# PREPRESS-1: Production Key, live "How to read our files" docs, and vendor as-built capture

**Mode:** PLAN FIRST (plan_mode). Touches order data and the vendor portal, so propose a plan, wait for Austin's review, then build.
**Source of truth:** `claude/prepress/PREPRESS-LAW.md` (v1, 2026-10-05). The vendor-facing text below is a subset of it.

## Why
For 15 years our proofs didn't match the order specs or what the factory actually produced, and the factory's judgment calls never came back into our records. In Hank's sheet, ~62 vendor changes were made and ~0 were captured back. Reorders then repeat old mistakes. We're fixing it with three things:
1. Every portal shows a **Production Key** for the order, generated live from the order data.
2. Every portal has a **"How to read our files"** page that stays current.
3. Vendors log **adjustments and as-built facts** in the portal instead of WhatsApp.

## 1. Production Key panel (order level)
Add a read-only "Production Key" card to:
- the vendor portal order view
- Handy's fulfillment portal order view
- the designer UI
- the admin order page

It's generated live from existing data. Don't add a new spec source.

Contents:
- Order number (PP-…), quote number, product, quantity, names/pieces
- Finished size, plus page size with 1/16 in bleed
- **Stock** (house paper name)
- **In-hand date** (or "No hard date" / "Not given"), **priority** (`design_priority`), estimated ship date. Highlight in amber when the in-hand date is within the turnaround.
- **Pay attention to:** `production_notes`, the order's special requests, and any open internal flags tagged `PAY-ATTENTION:` or `RISK:` in internal notes
- **Plate list:** the files of the latest **approved** proof version's package, with file names, process codes and a one-line meaning each. Parse the file name `PP-YYYY-NNNN_<SIDE>_<seq>-<PROCESS>_vNN.pdf`:

  | Code | Meaning |
  |---|---|
  | `CMYK` | Process colour |
  | `PMS-276U` | Spot ink PANTONE 276 U, delivered as a black-and-white plate |
  | `HF-CH-171M` | Hot foil, Chenhui 171M |
  | `RF-SCX-GOLD`, `RF-SCX-SILVER`, `RF-SCX-HOLO` | Raised Scodix gold, silver or holographic foil |
  | `SPOTUV`, `RAISEDUV`, `EMBOSS`, `DEBOSS`, `LP-…`, `CUT`, `DRILL`, `EDGE-…` | As named |

- The **approved proof** link, its version, and the date approved

## 2. "How to read our files" page (one page, linked from every Production Key)
Static content, editable by admins in a CMS-style table so Austin and the agents can update it. Sections:
- **Masks:** black (K 100%) = where the finish or ink goes, white = nothing. One file per ink set or finish, per side, all on the same page in register. Any other colour in a mask is an error: stop and ask.
- **Spot inks** come as black-and-white plates. The exact PANTONE is in the file name and on the proof. Check the proof for the colour.
- **Foil codes.**
  - Hot foil: `HF-CH-<Chenhui code>`.
    - The number is metallic, `M` means matte (171M–179M golds), `P` means pigment, `L…` means holographic.
    - Use our swatch card or the listed custom number.
  - Raised digital foil: `RF-SCX-GOLD`, `RF-SCX-SILVER`, `RF-SCX-HOLO`. Never mix the two systems.
- **No knockout under foil:** the ink prints solid and the foil goes on top. Bleed is 1/16 in, and the TrimBox is set in every PDF.
- **Rich black** is C60 M40 Y40 K100 for floods only. Small text is K100.
- **What to double-check:** foil lines and gaps (hot foil ≥ 0.6 mm; raised foil text ≥ 10 pt, coverage ≤ 30%); the stock is in stock; emboss on single ply; edge colour code; QR codes in dark ink.
- **If you change anything, log it** (section 3).

Vendor-facing, written in plain English. Admin can toggle per-vendor visibility and add per-vendor notes.

## 3. Vendor adjustments and as-built capture
Reuse **`spec_change_orders`**: it already has origin, field_path, before/after, reason_code, photo_urls, requires_reproof and customer_visible, and it has 0 rows today. Use `origin = 'vendor'`. Add only the columns that are missing:
- `stage`: quote | prepress | on_press | post_press | shipping
- `category`: paper_sub | foil_code | foil_area | line_weight | emboss_deboss | ink_pantone | coating | size_die | edge | fold | packaging | qty | capability | other
- `severity`: info | needs_approval | blocking
- `reason_text_original` plus `reason_text_en`
- `cost_delta_cents`, `schedule_delta_days`
- `decision`: pending | approved | rejected | countered, with `decided_by` and `decided_at`

In the vendor portal order view:
- **"Suggest / log a change"** button: a form with category, what we asked for, what you will do or did, why, an optional photo, and whether it needs our approval before printing.
- Creates a `spec_change_orders` row, plus an internal order message tagged `AS-BUILT:` that @mentions Francis and the orders-autopilot.
- `needs_approval` and `blocking` rows show on the admin order page and in the Production Key until they're decided.

**As-built step at ship (required before the vendor can mark the order shipped):**
- actual paper and caliper
- foil codes used
- die / emboss notes
- one first-article photo

Writes `job_specs.as_built_version` (the column exists but is unused). Reorders must start from as-built.

## 4. Proof page additions (customer-facing order page)
- Show the in-hand date (or "No hard date") and priority next to the proof.
- When a proof file has a second page titled "Production Key", show it as a second tab: "Proof" | "Production Key".

## Acceptance
- On PP-2026-0759 (test), the Production Key shows: 500, 3.5 × 2, 16pt smooth matte, in-hand "Not given", normal priority, and the 4 plates (`_1-CMYK_`, `_2-RF-SCX-SILVER_`, front and back) parsed into code meanings.
- A vendor test user can log an adjustment. It appears for admin with severity, and the decision flow works.
- The vendor can't mark shipped without the as-built step.
- RLS: a vendor sees only their assigned orders, and never prices or customer contact details beyond the ship-to they already see.
- No changes to customer emails, pricing, or status triggers.
