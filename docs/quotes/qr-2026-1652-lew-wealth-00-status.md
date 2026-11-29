# QR-2026-1652 · Jordan Clewner @ Lawless, Edwards & Warren (L.E.W. Wealth, Boca Raton) · 13-name team cards · 00-status

Updated 12 Nov 2026 ~21:30 UTC (Cowork, Austin chat). Owner: Austin (call Fri 13 Nov 15:55 Berlin / 9:55 ET, consultation 527b1fa9, Meet qdt-gcwx-zyq, [phone removed]). Quote id ffdbad82-4f58-4da1-8540-e7ee1637664b.

## SENT 12 Nov 21:24 UTC (emailed 21:26, provider 01a1d1a7…)
- Austin's personal message (founder register, -Austin) on the QR-1652 thread, msg f4d8c7af, cmd 9448e8a4, to jord926@gmail.com. Covers: stuck email owned; navy build; pre-dyed paper (edges blue or foiled), paper curated after order is live (premium range + cheaper house papers); sizes increased (WEALTH) and may go further; renders = AI production simulation, PDF proof counts; foil video link; prices; simpler build −12% ($2,645 vs $2,995 at 250); 171M pick, P81 alt; proofs per name, one name first option; ~3 weeks; asks team list + in-hands date for the call.
- 7 attachments in `messages/ffdbad82…/`: Proof v1 PDF (page 2 now = real foil chip photos 171M / P81 / 104 / P92 + blue-papers photo + video link), proof page 1 + 2 JPGs, 3 renders, blue-papers.png.
- Prices in the message (13 names, whole team): 100 $2,495 / 250 $2,995 / 500 $4,695 / 1,000 $7,295; gold edges $3,195 / $3,995 / $6,395 / $10,095. Simpler: $2,195 / $2,645 / $4,145 / $6,395 (edges $2,895 / $3,645 / $5,845 / $9,195).

## NOT DONE: quote page still shows the old 27 Oct cotton options
- quote.set_options failed twice (cmds a0ed8085, 7125a159): platform-wide outage, `quote_set_option_routes` missing (see `claude/command-center/inbox/2026-11-12-qr1652-lew-wealth-ideas.md`). Payload ready to re-run: copy cmd 7125a159's payload into a new insert once fixed. Austin told Jordan he'll update the quote page after the call, so re-cut it with what they agree.

## Customer data fixes (12 Nov)
- jordanclewner@gmail.com added as an `email_aliases` row on profile 913ce8a6 (jord926) (row 6ec7d3dd). Full merge via `merge_customers` refused from the agent session (needs a signed-in admin); do it from /admin if Austin wants the ticket/user rows combined (source a78dd679 → target 913ce8a6).
- Language reset to English: `customer_message_languages` jord926 → en/staff; chat f0fe9f2b → en/staff. (Was da, detected; made the first send fail with "Couldn't translate".)

## Build plan (Austin, 12 Nov)
- 32pt deep navy uncoated, dyed through. Front: clear foil leaves, matte gold 171M logo, light blue pigment foil disclosure, no deboss. Back: matte gold name + crest (crest debossed), light blue pigment title, white pigment (P92) contact lines. Edges navy or matte gold foil. WEALTH +30%, crest inner line → 0.15 mm, leaves knocked out under type.
- Landed estimate (cost book, VQR-2026-0008 scaled): 13 names ≈ $785 / $981 / $1,618 / $2,688; edges +$260 / $390 / $650 / $1,040. Markups 2.6–3.2×. **RFQ Hank before order** (plates in the proof, 7 masks).

## Next
1. Austin's call Fri 15:55 Berlin: confirm build, gold, edges, quantities, team list, in-hands date.
2. After the call (and once set_options works): re-cut QR-1652 options, quote.resend.
3. Hank RFQ with plates + renders.
4. Thread hold: none written (blocked from this session). Quote-closer follow-ups should see Austin's 21:24 message as the latest outbound and stay quiet.
