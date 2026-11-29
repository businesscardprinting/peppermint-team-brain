STAFF-ASSIST-2 · Staff assistant: recipe tools for Francis and the designers, team-wide caps, shortcut buttons

BUILD only. Do not publish. Additive migrations only (morning DB window). Builds on STAFF-ASSIST-1 (commit 05c1aa4c: /api/staff-assist, engine.server.ts, core.ts, staff_ai_runs, staff_ai_budgets, staff_ai_tool_modes, ai_price_book, /admin/ai-usage). Reuse all of it; no parallel engine.

Why: STAFF-ASSIST-1 covers summaries, customer drafts, renders and logo clean-up. The team's other bottlenecks are vendor file complaints (Francis), vendor RFQs (Francis), and designer layout work (Tom, Aurora). Austin also wants a hard team-wide monthly ceiling, so total spend can never surprise him.

Depends on STAFF-ASSIST-1b (server-side budget on every call, approval tokens on tool runs, untrusted customer text tags, price book as the single source of truth). Every new tool below must use those same mechanisms: confirm-card token for paid runs, untrusted-text tags for any customer or vendor text it reads, cost from `ai_price_book`.

## 1. New tools (all behind the existing ledger, budgets and tool modes)
Free / code-only:
- `preflight_file(file_id)`: reads a customer or production PDF/AI/EPS/SVG/PNG and reports in plain words: page size vs trim + 1/8" bleed, fonts not outlined, RGB vs CMYK, spot colours present, raster resolution at print size, hairlines under 0.25 pt, and the File Passport `vector_quality` from ART-BATON-1 when present. A Haiku call only writes the 3-line plain-English summary (cost logged).
- `pantone_lookup(hex | cmyk)`: nearest PANTONE Solid Coated / Uncoated and our Curated CMYK build from the existing colour tables. No AI.
- `data_merge(record, names_csv)`: duplicates the current approved proof layout for N names (text swap only), returns proof PNGs as INTERNAL drafts for the record. Code only; no AI.
- `upscale_4k(file_id)`: calls the Ops Bus action `files.nbp_upscale` from PREPRESS-NBP-1 when it exists (cached by file hash, own daily cap). If that action isn't built yet, the tool says "4K clean-up not installed yet" and nothing breaks.

Paid:
- `fix_file_for_vendor(order, complaint_text, file_id)` (Francis, Tom, Aurora): reads the vendor's complaint plus `preflight_file`, proposes the fix in plain words (thicken lines to ≥0.3 mm, convert to CMYK/spot, outline fonts, add bleed, separate plates), and after the staff member presses Go runs only the existing server-side prepress functions that already exist in the codebase; where no server function exists for a fix, it writes a precise designer task instead of improvising. Output: a new file version registered in `files` with lineage (never overwrite), plus a DRAFT vendor reply in English + Simplified Chinese for Francis to approve in the vendor thread. Respects ART-BATON-1: refused while a human holds the artwork baton. Sonnet; cap $1.00 per run.
- `draft_vendor_rfq(quote)` (Francis): builds the RFQ from the quote's specs and render images only (no customer name, email, company, prices or margins), as a DRAFT in the vendor thread plus a VQR row. Firewall check on the draft (reverse direction: no customer data to vendors). Sonnet; cap $0.10.
- `layout_concepts(record, brief, count_fronts, count_backs)` (Tom, Aurora): Opus writes true-size SVG layouts (3.5 × 2 in + 0.125 in bleed unless the record says otherwise) using only our licensed fonts and house spec; the server rasterises them to PNG previews (no image model). Default 3 fronts + 3 backs. Outputs are INTERNAL working files (SVG is a source file: never auto-attached to customer threads). Opus is justified here because layout quality is the whole point. Cap $1.50 per run; the "ask" mode shows the estimate first.
- `identify_font(file_id)`: Sonnet vision names the likely typeface and the closest family we license. Cap $0.05.

## 2. Caps that can't be exceeded
- `staff_ai_settings` singleton (owner-edit only): `team_monthly_cents` default 30000 ($300), `alert_at_pct` 80. Server-side: before any paid tool call, check the team's month-to-date spend (all staff except Austin); at 100% paid tools are blocked for everyone except Austin with "Team AI budget for this month is used up, ask Austin". At 80% one Needs-you card for Austin ("Team AI spend at $240 of $300 this month. Raise the cap or leave it?"), once per month.
- `staff_ai_tool_caps` (tool, max_cents_per_run, max_runs_per_user_per_day), seeded from the per-run caps above plus STAFF-ASSIST-1's paid tools (write_customer_message $0.25, generate_image $1.00 per request, Recraft tools $0.50). Enforced server-side before the call; owner page edits them.
- Change Francis's and each designer's default daily budget to $5 (Bailey stays $10, Austin unlimited), per the kickoff plan. Editable on the owner page.

## 3. Shortcut buttons above the chat
Five buttons that prefill the chat with a short form, scoped to the current record and shown only where they make sense: "Customer update" (quote/order), "Requote from notes" (quote: calls the existing `create_staff_ai_quote` RPC with the notes), "Render it" (quote/order), "Fix file for vendor" (order), "Vendor RFQ" (quote). Designers also see "Layout concepts" on quotes and orders. The chat can still do anything a button can; buttons never do more than the chat can.

## 4. Spend visibility
- One line in Needs you / the Bridge daily: "Team AI yesterday: $X (Bailey $a, Francis $b, Tom $c, Aurora $d) · orders moved: N". Read from `staff_ai_runs`; no AI.
- `/admin/ai-usage`: add month-to-date vs team cap, spend by tool, and "AI $ per order moved" for the month.

## 5. Feedback → rules only with Austin
Every 👎 with a reason is already stored on the run. Add a weekly digest row (computed on page open, no cron) on `/admin/ai-usage` grouping 👎 reasons by tool, with a "Propose as rule" button that creates a Needs-you card for Austin. Nothing becomes a rule without his approval.

## 6. Safety (unchanged and enforced in code)
No tool sends customer or vendor email, changes prices or discounts, changes order status, releases source files, or edits pricing rules. Firewall lint on every customer draft; reverse firewall (no customer data) on every vendor draft. Staff only.

## 7. Tests and build
Unit tests: team cap block at 100% (Austin exempt), 80% alert fires once per month, per-tool cap enforcement, reverse firewall on vendor drafts, baton refusal in fix_file_for_vendor, layout SVG trim/bleed dimensions. One e2e as a staff user: preflight a test order file, then `fix_file_for_vendor` dry run producing a draft vendor reply and a new file version. Run the full `bun run build` (all prebuild guards + vite build) and fix until it exits 0. Use chunkedIn() for any .in() list and Shell/FormMeasure for widths. Report files changed, migrations, and the cost of every test call.

BUILD only. Do not publish.
