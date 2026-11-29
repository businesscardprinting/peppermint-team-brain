# VENDOR-ROSTER-1 · Bob and "Ask vendor" can quote with our whole vendor directory · CLF retired to finish-only

BUILD only. Do not publish. Staff admin only; nothing customer-facing changes. One small additive migration (below). No new AI route, no cron, no new edge function unless the existing VQR email sender needs a small extension. Read `src/lib/vendors/AGENTS.md` first and follow it (no FKs on `vendor_*` hub tables, RFQ rows carry QR/PP numbers only, internal-only imports).

**Database window:** follow the standing 06:00–12:00 UTC window. Outside it, write the migration to `.lovable/pending/vendor-roster-1.sql`, build and test against typed shapes + fixtures, and say so. I'll send "apply VENDOR-ROSTER-1 migration" inside the next window.

## Why (Austin, 28 Oct 2026)
> "We need to find a way to empower Bob, our little AI helper, with our full list of vendors. It shouldn't be that requests for vendor quotes are just limited to Hank, Vigor, and CLF. In fact, I'd like to take CLF out of our website and out of our rotation. I only want him there to finish current jobs."

Today:
- The quote page **Ask vendor** dialog and Bob's vendor-quote action only list **portal vendors** (`vendor_companies` / vendor-role users: Hank Team, Vigor, CLF, test). `vendor_quote_requests.vendor_id` must be a portal user, so the ~415 vendors in `vendor_directory` (CARDMAKER, RFIDup, Strong Man Golden Card, Union, ZF, RZX, Jinlicai, JLC, the Korea and EU shops…) can't get a VQR. Agents work around it with hand-written Gmail RFQs.
- **CLF is still auto-assigned.** `vendor_product_mappings` (seeded 4 Mar) maps **Metal, Wood, NFC → CLF**. Since Austin's 15 Oct "no new work for CLF" rule, PP-2026-0736 (15 Oct), PP-2026-0828 (15 Oct) and PP-2026-0904 (24 Oct) were still assigned to CLF. Routing rule `C1 "Metal, wood, NFC → CLF"` was set to `retired` by an agent on 28 Oct; the mappings are still there.

## 1. CLF → finish-only (and a reusable state for any vendor)
- Migration: `vendor_companies.lifecycle text not null default 'active' check (lifecycle in ('active','finish_only','retired'))`. Set CLF (`b825675e-62ca-421e-8169-5b535d9ded89`, portal user `c1624a73-9584-4673-bcf0-bdd3214d66a7`) to `finish_only`.
- Migration: delete the three CLF rows in `vendor_product_mappings` (Metal, Wood, NFC). Do **not** remap them: metal, wood and NFC orders now land as "needs a vendor" for a human (Francis / Orders Autopilot) to pick using `vendor_capabilities`. Put the deleted rows in the reply and in the rollback SQL.
- `finish_only` means:
  - Hidden from **every** picker for new work: Ask vendor, order + item assign dropdowns, routing suggestions, vendor router, Bob's tools, Studio/estimator vendor hints, any agent prompt listing vendors.
  - Server-side guard: assigning a `finish_only` / `retired` vendor to an order or item it isn't already on, or creating a VQR for it, is refused with "CLF is finishing current jobs only. Pick another vendor."
  - Still works for its **11 open orders** (0620, 0672, RPP-0537, RPP-0528, 0685, 0736, 0751, 0775, 0789, 0828, 0904): vendor portal, accept links, proofs, tracking, invoices, readbacks all unchanged. Staff see a small neutral chip "Finishing only · no new work" next to the vendor name on those orders.
  - When a `finish_only` vendor has zero open assignments, show "Ready to retire" on its /admin/vendors page (no auto change).
- Grep the whole codebase for `CLF`, `clfcard`, `c1624a73`, `b825675e`: remove CLF from defaults, seeds, hard-coded vendor lists, staff-assist/Bob prompts, routing hints, examples and copy. Keep historical data and past order history. Confirm in the reply that no customer-facing page, email or file name shows CLF (firewall).

## 2. Ask vendor: the full directory
- Migration on `vendor_quote_requests`: add nullable `directory_id uuid` (no FK) and `recipient_email text`; make `vendor_id` nullable with a check that one of `vendor_id` / `directory_id` is set.
- The vendor picker becomes a search over `vendor_directory` joined to portal vendors:
  - Excluded: `status` dropped/paused, `viability = 'no'`, no email in `contacts`, and any portal vendor whose lifecycle isn't `active`.
  - **Suggested for this spec** first: infer the capability from the quote's product + spec (metal, metal-nfc, hybrid-metal-pvc, pvc, nfc-pvc, wood-nfc, letterpress, foil, thick/duplex, packaging, stickers…; reuse any existing classifier) and rank from `vendor_capabilities` (primary → backup → testing), then reply speed and last contact. Show rank chip, country flag, last contact, "prospect" badge.
  - Then **Portal vendors**, then **All** (search by name, slug, country, capability).
  - Multi-select up to 8. One VQR per vendor, all sharing one spec pack. Also create/attach one `vendor_rfq_rounds` row + `vendor_rfq_recipients` per vendor (existing `vendor.rfq_round_upsert` / `vendor.rfq_log` logic) so the round shows under /admin/vendors → RFQs.
- **Sending:**
  - Portal vendors: unchanged (portal + today's email).
  - Directory vendors: email through the same sender the VQR email uses today, reply-to info@printpeppermint.com, subject carries the VQR reference. If `vendor_directory.language` is zh (or country CN/HK/TW), Chinese first, English below; reuse the existing translation helper if there is one, otherwise bilingual template text plus the spec in both.
  - Prospects (status `prospect`, never quoted for us) get a two-line intro above the spec: Print Peppermint is a US premium print studio shipping to 30+ countries; we place small, frequent specialty jobs and are looking for long-term factory partners; quotes by email please, no calls.
  - Firewall unchanged (`vendorFirewall` / `buildSpecPack`): specs only, no customer name, no our prices, no other vendor names, raster art links only, never source files. Every RFQ includes at least one visual (render, proof raster or diagram) when the quote has one.
  - Standing questions on every directory RFQ: unit price per tier, setup/tooling, freight + incoterm to the ship-to (DDP preferred), production + transit days, MOQ, first-article photo/video, payment terms, which paper and foil brands they can easily buy (and sample books).
- Replies come back by email; the existing "enter vendor cost" flow on a VQR must work for directory rows too (and write `vendor_rfq_recipients` landed/price fields).
- Gates unchanged: asking for a quote from a prospect is fine; **awarding or assigning work to a prospect stays Austin's call** (existing Needs-you path).

## 3. Bob (staff assistant) + agents
- Bob gets two tools (and the Ops Bus action `vendor.request_quote` gets the same payload):
  - `vendor.find({ capability?, country?, query?, limit? })` → directory rows with rank, viability, last contact, reply speed, lifecycle; never returns finish_only / retired / dropped / viability no.
  - `vendor.request_quote({ quote_id, vendors: [slug | directory_id | "suggested"], capability?, tiers, note, include_visuals })`, max 8. `"suggested"` = top 3 by capability rank (plus Hank when the spec is paper specialty: letterpress, foil, thick, edge, emboss).
- Before sending, Bob shows one confirm card listing recipients and the spec summary ("Send to CARDMAKER, Vigor, Strong Man Golden Card, RFIDup?"), one tap to send.
- Remove any hard-coded vendor list from Bob's system prompt / knowledge; it reads the directory at runtime. Bob never names vendors in anything customer-facing.
- Bob answers "who can make X?" from `vendor_capabilities` + directory notes.

## 4. Seed check (data already in place, just verify it shows)
`vendor_directory.slug = 'strongman'` (Shenzhen Strong Man Golden Card, 3001496771@qq.com, language zh) has capability rows metal / metal-nfc / hybrid-metal-pvc at rank `testing`. On a metal-NFC quote it must appear under Suggested next to CARDMAKER, RFIDup and Vigor.

## Tests + reply
- Unit: finish_only guard (assign + VQR refused; existing assignments untouched), picker exclusions, capability inference for 8 sample specs, suggested ranking, bilingual template selection, firewall on directory emails (no customer name / price / vendor names), `vendor_id` xor `directory_id` check.
- Browser: Ask vendor on a metal-NFC quote → Suggested shows CARDMAKER, RFIDup, Strong Man, Vigor and not CLF; multi-select 3 → 3 VQRs + 1 round; CLF order page shows the finishing chip; Bob "get quotes on this from metal NFC makers" → confirm card → send (mock the email in tests).
- Screenshots: Ask vendor picker (desktop + 390 px), Bob confirm card, CLF order with chip.
- Run the full `bun run build` until it exits 0.
- Reply with: commit, files changed, migration (applied or parked), deleted mapping rows, tests, screenshots, and rollback SQL (lifecycle back to active, mappings re-inserted, columns dropped).
