# Source files policy: show rasters, never hand over sources unpaid

Owner: Austin. Stated 2026-10-04 (Cowork, on QR-2026-1270 Nadia / Manahel Odai). Applies to every agent and every human on the team: Estimating, Reply Responder, Orders Autopilot / Prepress Desk, Order Concierge, Live Chat, Agent Quote Desk, Studio, designers.

> "Make sure we don't ever give them the vector files or something before they pay. We just show them. We always show the client the raster previews or renders, but we never expose them to the source file, like the vector print-ready files, unless they have specifically hired and paid us to have access to those source files."

## The rule
1. **Customers see rasters only.** Renders, flat JPG/PNG previews, the digital PDF proof (flattened, watermarked or low-res raster inside the PDF), photos and videos. Nothing a customer can open in Illustrator and print from.
2. **Source files are never exposed** unless the customer has specifically bought source-file access and paid for it. Source files include: SVG, AI, EPS, editable or vector PDF, PSD/layered files, die lines, foil / emboss / ink separation plates, print-ready press files, traced logos and lettering, and the scripts or layer PNGs that rebuild them.
3. **Paying for a print order is not paying for the source files.** We build the print file in-house to print their order; the files stay with us. The editable source / vector package is a separate, premium-priced deliverable Austin prices. Don't mention it before the customer has ordered; after that, only Austin offers it.
4. **No leaks through side doors:**
   - Never attach an SVG/AI/EPS/vector PDF to a quote or order message, portal upload, email, chat or vendor-to-customer thread. (`agent_upload_ticket` already blocks SVG from customer email; keep it that way for every format above.)
   - Customer-facing PDF proofs are flattened raster, never the live vector press file.
   - Public marketing (case studies, Inspiration, Pinterest, social) shows rasters only. No downloadable vectors, and no clean full-resolution isolated marks that work as a ready-made print file (show them at web size, in context, or half-built as construction plates).
   - Vendors get press files; vendors never send files to customers.
   - Project docs, private storage and repos may hold sources; links to them never go to customers.
5. **When a customer asks for "the file", "the vector", "the AI file" or "the logo":** say kindly that the print files are built and kept in-house for production, offer the raster preview or the digital proof, and hand the request to Austin as an Ask (he quotes the source package). Don't refuse rudely and don't send anything.
6. **QA hard fail:** any customer-facing message, attachment, page or link that exposes a source file without a recorded paid source-file purchase.

## Their own files
A customer's own uploaded files (their logo, their artwork) are theirs; sending a customer back their own original is fine. What we built from it (cleaned, traced, rebuilt, separated) is ours until they pay for it.

## Checked 2026-10-04
QR-2026-1270 storage holds only JPGs (renders, flats, layout proof). The `ai-visualizer` bucket holds no Manahel Odai SVG/PDF/AI/EPS. The case-study plates are 2400 × 1500 raster diagrams; the vector-trace plate shows the calligraphy half filled, half as outline, so it isn't a usable print file.
