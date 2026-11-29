# PRINT-RULES-1 · Bake Austin's ink-on-black, white-ink and UV-substitute rules into the site and agents

BUILD only. Do not publish. **No migration** (data rows are already written; see below). No new AI, cron or edge function. Read the nested AGENTS.md files before editing (`src/lib/production-plan/`, `src/lib/studio-next/`, `src/components/`).

## Why (Austin, 29 Oct 2026, after a PP-2026-0941 production check with Hank)
These are house rules every agent and every page must know without asking the vendor:
1. **Colour on true black paper = hot foil.** Coloured "ink" on black paper is done by hot-foil stamping. When it should look like ink, use non-metallic **pigment foils** (dried ink on a foil liner). Pantone/spot or CMYK inks cannot be printed straight onto black paper.
2. **The one exception is spot white offset ink.** It's used when text must be white (small type, QR codes). It is an opaque, silkscreen-style white, normally a **double hit (two passes)**, and it is crisper than white or cream pigment foil on small type. It is a clean white leaning slightly grey and **cannot be warmed toward cream**, so warn the client when their design colour is warm. No other spot inks go on black paper.
3. **Spot-UV look on uncoated paper:** flat = **clear (transparent) hot foil**; raised = **clear raised thermography ink**. UV doesn't work on uncoated stock.
4. **Raised spot gloss (Scodix-type raised UV)** is fine on **soft-touch laminated** paper and on **matte oil-coated** paper. Standard, never a question for the vendor.
5. **Uncoated paper usually can't be laminated.** For a black soft-touch card, use black soft-touch paper (the vendor stocks 330 gsm; two layers bonded = 660 gsm), not uncoated black board plus laminate.
6. **Spec plans aren't 100% literal.** Read the client's aesthetic intent, pick the lowest-risk, most luxurious build on their behalf, and tell the client only what changes in the look.

Already in the database (don't duplicate):
- `curation_knowledge`: 6 rows with source `austin-cowork-2026-10-29-ink-on-black`.
- `vendor_process_capabilities`: Hank (`40791c5e-…`) now has `white_ink`.

## Do
1. **Production plan validator** (`src/lib/production-plan/validate.ts` + any SQL mirror; if a SQL change is needed, park it in `.lovable/pending/print-rules-1.sql` and tell me):
   - `ink_on_black`: warn on any `spot_pms` / CMYK op on black stock, except `white_ink`. The message says to use pigment foil (or offset white for white text).
   - New warn `spot_ink_on_black`: any non-white spot ink on black paper → "Spot inks don't print on black paper: use a pigment foil".
   - `uv_on_uncoated`: change the hint to "Use clear foil (flat) or clear raised thermography (raised)".
   - `foil_over_ink`: suppress it when the ink op is `white_ink` and the notes/elements show separate areas, or downgrade it to info. It fires falsely on 0941.
   - New info `laminate_on_uncoated`: uncoated stock + soft-touch/laminate coating → "Uncoated paper usually can't be laminated: use soft-touch paper".
   - Don't warn on raised UV over soft-touch or matte-coated stock.
2. **Knowledge the agents and staff read:** add these 6 rules, in plain words, to:
   - the prepress training doc (`src/data/training/prepress.md`, the finishes/substrates tables and checklist);
   - `.lovable/memory/tech/production/house-spec-law.md`;
   - the staff assistant / Bob canon (wherever STAFF-ASSIST canon lives);
   - the quote builder / Studio rule banks and the feasibility checks that pick a build. In particular, "white ink on black" must route to offset white for small type/QR, and to pigment foil otherwise. A request for Pantone ink on black stock must become a pigment foil.
   - Any customer-facing guide or FAQ that states otherwise (search: "white ink", "spot UV", "thermograph", "black paper", "uncoated"). Customer copy describes the look, never vendors or costs.
3. **Grep for contradictions** (e.g. "spot UV on uncoated", "Pantone on black", "white ink" defined only as pigment foil) and fix or list them.

## Tests
Validator unit tests for every rule above, including the 0941 plan shape (black soft-touch 660 gsm, white_ink + hot_foil + raised_uv → no false warnings). Run the full build and fix until it passes.

## Reply with
Files changed, the contradictions you found or fixed, and the 0941 plan run through the new validator.
