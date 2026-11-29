# File Checker (customer + team preflight) · status

**Opened:** 2026-10-27 · Cowork (Austin chat) · Stage: discussion, nothing sent to Lovable yet

## Ask (Austin, 27 Oct)
Self-serve customers get quick, real-time feedback on their print files, plus automated prepress fixes where we can. The model is Print.com's Studio checker (resolution, size/dimensions, bleed, safe margin, binding). Designers and order processors use the same tool before files go to a vendor or trade printer (4over, Print.com). Austin isn't attached to Print.com's UI.

## Decisions (Austin)
- **27 Oct ~21:00 UTC:** yes to a **free public "print file checker" page** as a lead magnet. Pulling in graphic designers is welcome; it's a funnel.
- **Constraint (Austin):** it must not cost real server bandwidth or AI tokens. **All code, no LLM.** Agreed shape:
  - The free page runs Tier 1 **entirely in the visitor's browser**. The file is never uploaded, so it costs $0 per check and uses no storage. We can say "your file never leaves your computer".
  - Hard caps in the page: file size (e.g. 100 MB) and page count.
  - No AI call anywhere on the free page.
  - Server work (Tier 2 deep check, auto-fixes) only on the paid or logged-in path: email capture, a quote, or an order. It is code-only (CPU cents, no tokens), behind a rate limit plus Turnstile.

## What already exists (don't rebuild)
- **FILE-PASSPORT-1** (9 Oct, `claude/estimating-dept/file-passport/`): a code-only passport per customer file: vector/raster, fonts, ppi, spots, size and bleed, RGB, hairlines.
- **STAFF-ASSIST-4/6**: staff "file check" card (Ready to print / Check / Not printable), bleed-aware ppi, and canvas overlays (trim, bleed, safe, low ppi in amber).
- **pp_preflight.py** (prepress + art-director): specialty mask checks for foil and raised UV (stroke and gap floors, coverage, type height).
- Message-board idea from 21 Oct: automatic, no-token preflight on Studio/quote uploads, writing a 🧪 note.
- **Gap:** no customer-facing checker at upload, no single per-product rules file, no auto-fix step, no vendor pre-submit check.

## Print.com Studio checks (from knowledge.print.com/helpcenter/studio)
Completion and empty pages, image resolution (150 dpi for large format, 300 for small), scaled files, missing and embedded fonts, format and dimensions vs the order, bleed, white margins, safety margin, colour coverage, CMYK conversion (spot colours are not handled well), hidden layers, window position, contour cut, spot refinement, creases, certified PDF (paid tiers), minor technical corrections. No vendor is named. Its "Bleed not added" is a warning only; it does not auto-add bleed.

## Proposed shape
1. **One rules file per product** (JSON: trim, bleed, safe, min ppi, page count, allowed processes, vendor variants such as 4over 1/16 in vs EU 3 mm), generated from production-rules.md and the training tables. Customer, staff, agents and vendor pre-submit all read it. On the free page the visitor picks a size or product from a list, with a "custom size" option.
2. **Tier 1, instant in the browser, $0 per run:** pdf.js (Apache-2.0) + pdf-lib (MIT). It checks:
   - page size vs the product, TrimBox and BleedBox, whether bleed is present;
   - effective ppi of each placed image inside trim (bleed-aware);
   - RGB or spot colour present, fonts embedded, page count;
   - for JPG and PNG: pixel size → ppi, and aspect ratio vs trim + bleed.
   Pages show trim, bleed and safe overlays.
3. **Tier 2, a server deep check using the passport worker** (poppler, pikepdf, Ghostscript; license check first, since Ghostscript and MuPDF are AGPL). It checks:
   - TAC, hairlines, spot names, rich black on small type;
   - Peppermint specialty rules: foil and letterpress floors, raised-UV coverage, no QR code in foil.
4. **Auto-fixes:** add bleed (mirror or extend the edge), scale or centre to trim, RGB→CMYK with an ICC profile, flatten. Each fix shows the customer "your file" next to "fixed" as rasters, and the customer accepts with a clickwrap sign-off.
5. **Same engine for the team:** a "Pre-submit check" for 4over and Print.com against that vendor's spec, run before upload.

## Funnel on the free page (draft)
- The instant result is free, with no sign-up.
- **"Email me the PDF report"** (built in the browser) captures the lead and tags it `file-checker` in the email programme.
- **"Fix it for me"** (auto bleed / fit / CMYK) uses the server path. It needs an email, or comes free with an order.
- **"Print it with us"** carries the file and size straight into the Quick Ship / quote flow.
- Specialty upsell lines ("This would look great in foil" + a link to the foil guide) are rules-based, not AI.
- SEO targets: "print file checker", "check bleed PDF", "PDF preflight online free", "business card file checker".

## Not doing
Copying Print.com's code or decompiling desktop software, because of licence risk, and it isn't needed. The standards are public (GWG 2015/2022, PDF/X-4), and the paid pro engines (callas pdfToolbox, Enfocus PitStop) can be added later if needed.

## Pending
- [ ] Confirm whether FILE-PASSPORT-1 was published and what it returns today (check DB `file_passports` / the Lovable send log).
- [ ] Booklets and binding (page count ×4, spine, creep, gutter) parked until a booklet product exists.
- [ ] Keyword check for the free page (Ahrefs/DataForSEO volumes) before the page copy.

## Next step
1. Draft the rules JSON for the top sizes (business cards, flat cards, postcards, A-sizes).
2. Draft FILE-CHECK-1: one browser-only engine, used both on `/tools/print-file-checker` (free, public) and on the Quick Ship upload. Send it in the 06:00–12:00 UTC code window.
3. FILE-CHECK-2: the server fixes + staff vendor pre-submit.
