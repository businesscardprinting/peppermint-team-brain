# Policy: our real logo on every customer deliverable

Owner: Austin. Set 2026-10-04 (Cowork, after the PP-2026-0756 Bear Six proof v1 went out with "PRINT PEPPERMINT" typed as plain text instead of the logo).

> "Every single proof version or file that we prepare and deliver to the client needs to have our actual Print Peppermint logo in it… I don't ever want to see these generic templates or proofs without our branding on them."

## The rule
1. Everything we make and hand to a customer carries the **real Peppermint logo** (coral pinwheel + "peppermint" wordmark), exactly as in the site header. That covers:
   - every proof version (JPG and PDF)
   - 2D layout proofs
   - prepress-check and comparison sheets
   - Studio Notes images
   - colour-step photo boards
   - vendor-free spec sheets
   - README/cover sheets that ride along with any file pack
2. Never type "PRINT PEPPERMINT" or "Peppermint" in a font as a stand-in for the logo. Never use a generic asterisk or a template header. Footers say "Peppermint · printpeppermint.com" next to the coral mark. The company name is "Peppermint" (Austin, Oct 2026).
3. **One source, no guessing.** Use `claude/brand/pp_brand.py`:
   - It carries the logo SVG lifted verbatim from the live site header (printpeppermint.com, coral hsl(354 100% 65%) = #FF4D5E).
   - `proof_header()` puts the logo top-left with the proof title and order number top-right.
   - `proof_footer()` adds the coral mark + "Peppermint · printpeppermint.com".
   - `paste_logo()` / `logo_png()` cover anything else.
   - Standalone files: `claude/brand/peppermint-logo-dark.svg` (light backgrounds), `peppermint-logo-light.svg` (dark backgrounds), `peppermint-mark.svg` (pinwheel only).
   - If the site header logo ever changes, re-lift it from the live header and update these four files together.
4. **Not inside the customer's own artwork.** Their print masters, plates and paid logo/source packs stay clean of our logo. A branded cover sheet or README rides along instead.
5. **Pressman hard fail:** any customer-facing proof, sheet or image without the real logo in the header. Fix it, then re-check.
6. The future vector engine `/export` (`claude/kickoff/vector-engine-kickoff.md`) builds the proof frame through the same `pp_brand` module.
