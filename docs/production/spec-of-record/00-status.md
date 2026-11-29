# Spec of Record ("the bible") · 00-status

Owner: production lane (Cowork, Austin chat 29 Oct 2026). Rule: `claude/agent-ops/override-2026-10-29-reorders-match-spec-of-record.md`.
Trigger case: PP-2026-0545 Elnaz Torabi (`claude/quality/pp-2026-0545-elnaz/00-status.md`).

## The problem in one line
A customer's real build lives in five places (quote option, order line, proof spec block, vendor packet, vendor's memory) and nothing compares them, so a reorder can silently drift on thickness, edges or paper. Austin: it happens "from time to time: it's either our fault, the customer's fault, or the vendor gets the specs mixed up."

## Design (server-side code, no recurring AI tokens)
1. **`spec_records` table: one row per customer per card design.**
   - Keys: customer (user_id + email + phone aliases + team), design key (e.g. "Ely & Mario square").
   - Fields: size, corners, paper name + colour, **thickness (pt + mm, required)**, front process, back process, foil codes, **edges (none / foil code / painted colour)**, plate lineage keys, vendor, as-built notes, source order, confirmed_by, confirmed_at.
   - Written from the approved proof's spec block, then **confirmed as-built** when the vendor's finished-piece photo gets GO.
2. **Reorder detector.** Any new quote or order whose customer has a spec record shows a "Last time: PP-…" panel on the quote, the proof and the vendor assignment, with a red diff chip per field that differs. `quote.send` and release to production are blocked until each diff is marked "customer asked" (with the message id) or fixed.
3. **Proof vs order vs vendor diff.** On proof approval, compare the proof spec block, the order line and the vendor `final_specs`. Any mismatch: release is blocked and a Needs-you card says "update order + invoice the difference?" with one-click apply.
4. **Vendor assignment can't publish with empty `final_specs`.** It is prefilled from the approved proof; thickness and edges are required fields.
5. **Backfill:** build records from every shipped order since Apr 2026 (order line + approved proof text), and flag rows where those two disagree. Legacy customers (pre-2026) get a record the first time staff confirm it from the Zendesk archive or the vendor.
6. **Customer-facing:** the reorder page shows "Same as last time" with the spec list, so the customer confirms it in one tap (rasters only, firewall applies).

## Status
- Rule written (29 Oct).
- Lovable prompt SPEC-RECORD-1: NOT SENT. It's a build with a migration, so it goes in the 06:00–12:00 UTC dev window after Austin's go (cost: Lovable credits only, no AI at run time).
- 0545 itself: vendor brief sent with the thickness question, see the quality status doc.

## Next step
Austin says go → send SPEC-RECORD-1 (items 1–4) in the next morning window; backfill (5) and customer view (6) as SPEC-RECORD-2.
