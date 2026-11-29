# Chargeback and refund sweep — Oct 1, 2026

Read-only sweep of Stripe (Peppermint account), PayPal, and the Peppermint platform DB (orders, messages, proofs, shipments, tickets, consultations). Nothing was sent, refunded or changed. Gmail was not searched (no search tool on the connector), so customer emails sent outside the platform may be missing — Jordan Pick says he emailed twice.

## 1. Formal disputes

| Processor | Case | Amount | Reason | Status |
|---|---|---|---|---|
| Stripe | du_1UGLlP — Julia Melchior, PP-2026-0643 | $895 (+$15 fee) | product_not_received | **OPEN — evidence due Fri Oct 2, 23:59 UTC (Sat 01:59 Berlin). Nothing submitted yet.** |
| Stripe | du_1Tn9Ig — Alex Katz | $1,238 | product_unacceptable | Lost (June) |
| Stripe | du_1Tmhsj — James Mayo | $550 | product_unacceptable | Won (June) |
| PayPal | PP-R-ECN-629181034 | — | unauthorised | Won (May) |

Julia is the only open dispute. No other Stripe or PayPal disputes exist.

## 2. Refund / cancel requests that could become chargebacks

Ranked by risk.

### A. Jordan Pick — PP-2026-0635 — $522 paid Sep 3 — HIGH
- Repeat customer since 2022 (4 earlier orders).
- Proof v1 Sep 6 (Grace), he asked for the gradient back and the Instagram icon removed; v2 Sep 7. Then nothing from us for 11 days.
- Sep 18 he says he already sent two emails asking for a refund. He has asked for a refund 4+ times since. Francis told him twice to book a call with Austin; he declined ("I have work and obligations… I've already made it clear in my email"). No reply from Austin.
- No proof approved, nothing produced.
- **Fault: ours.** Slow proofing, his emails missed, refund routed into a call he doesn't want.
- Phone: [phone removed].

### B. William Simmonds — RSP-16795-2 (orig. SP-16795, $576.45, Feb 2026) — HIGH, legal
- Managing attorney. Third attempt (original + 2 reprints) still has gold-foil registration problems.
- Booked a call for Sep 23 17:35 Berlin with the note "third failed attempt… my full refund, and why we won't be working with your company again". Sep 23: "Austin decided not to call me?" His rebooked Sep 24 slot was **cancelled by admin**. Unanswered since. Writes "I reserve all rights."
- **Fault: ours** (three failed runs + missed call).
- Legally: after repeated failed reprints, a reprint-only remedy "fails of its essential purpose" (UCC 2-719(2)) and he gets refund rights back.
- Paid in the Shopify era — refund goes through Shopify/PayPal, not Stripe.
- Phone (signature): mobile [phone removed].

### C. Brandi Stottern — PP-2026-0602 — $450 ($375 + $75) — MEDIUM
- Proof approved Aug 28, order in production. Sep 5 asked to cancel (agent resigned). Austin asked why; she answered the same day. **No reply for 26 days** (ticket ST-260905-001 still open).
- **Fault: her change of mind; ours for the silence.** Policy doesn't owe a refund after production.
- Phone: [phone removed].

### D. Alex Ruiz — RPP-2026-0417 (orig. PP-2026-0417, $495) — MEDIUM
- First run: unpainted/rough edges. Reprint: edges fixed but bronze/copper foil instead of the approved orange metallic. Photos sent Sep 29; Francis escalated to Hank Sep 30. No customer reply since.
- **Fault: vendor/ours.** Two failed runs → same 2-719(2) exposure.
- Phone: [phone removed].

### E. Thomas Wood — PP-2026-0700 — $155 — LOW–MEDIUM
- Hard date 9/29. Asked twice to stop and refund if it couldn't land 9/29; Francis confirmed production + free Next Day Air. Shipped 9/29 (UPS 1Z2A61010124083049), customer said tracking showed 9/29 noon.
- **Verify delivery.** If it arrived 9/29, fine. If late, refund — he explicitly made the order conditional on that date.

### F. Jacob McComber — PP-2026-0623 — owed shipping charge — LOW, easy
- We cancelled (we printed v1 instead of approved v3), refunded $325 on Sep 21. The separate shipping invoice ($55 in the ledger; he says $79) was **not refunded**; he followed up Sep 22 and 25.
- **Fault: ours.** Refund the shipping charge.

### Being salvaged — watch
- **Nodari Rizun — PP-2026-0529 ($663).** Asked for a full refund 5×. Austin's call Sep 29 turned it around: free reprint, proof v3 sent (opaque white PVC, matte gold, vCard NFC). Waiting on his approval.
- **Kory Cooper — PP-2026-0565.** Quality concerns; Bailey sent a findings deck Sep 30, call Sep 30, reprint planned.
- **Reprints in progress:** Hannah Schwartz 0542, Mark & Moses Fox 0551, Mariya Sokolyuk 0539, Victor Malave 0679, Erik Soriano 0528, Cassie Scroggins RPP-0557 (ETA Oct 14–19, she's asking).

### Resolved
Heather Hill 0589 refunded $485 (Sep 29) · Aaron Hassler 0338 refunded $620 (Sep 23) · wood/metal duplicate 0620/0680 refunded $558 (Sep 24).

## 3. Julia Melchior — evidence pack (due Oct 2 23:59 UTC)

**The key fact:** she filed the chargeback on **Sep 16, 16:32 UTC** — then kept the order alive for 9 more days:
- Sep 18–20: requested proof edits (grey CEO/PRESIDENT, email typo, colour checks).
- **Sep 21 17:53 UTC: "Hi team, the last one is approved and signed. Please let me know when the cards are printed and sent."**
- Sep 24: asked for the production date; "Will wait for your reply tomorrow!"
- **Sep 25: told ETA Oct 14–16 → "Perfect!"**

So "not received" is premature: goods are custom, approved by her after the filing date, and not yet due.

**Timeline for the submission**
- Aug 31–Sep 3: quoting; Sep 3 18:25 Berlin phone consult with Austin; she paid $895 Sep 3 (IP 173.68.245.27).
- Sep 4: Austin confirms payment, sends proof v1 (corner options). Same day she asks to keep her original design.
- Sep 7–8: her files were raster TIFF-in-PDF; she authorised the $75 vectorisation ("please charge the $75…").
- Sep 9–12: technical back-and-forth on laser cut vs raster engrave; pressman flagged the globe icon.
- Sep 13–15: she asks for a refund 3× — **our weak point: no reply until Sep 16 (Francis) / Sep 16 16:39 (Austin).**
- Sep 16 16:32 UTC: chargeback filed. 16:39: Austin asks for a call and resends the proof.
- Sep 18–21: edits, then written approval of v6 (above).
- Sep 24: production files prepared; Sep 25: ETA Oct 14–16 given and accepted.

**Attach:** full order thread export (PDF), proof v6 PDF, her Sep 21 approval message, Sep 25 "Perfect!" message, ToS/refund page as of Sep 3, invoice, photo of the produced cards if they exist.

**Gaps:** v6 was never approved with the button (approved_at is null — approval is in the thread only). There is no logged ToS checkout acceptance for this order (see §5).

**Fill in Stripe fields:** product_description, customer_communication (thread PDF), service_documentation (proof v6 + approval), refund_policy + disclosure, uncategorized_text (the narrative above). Leave shipping fields blank — not shipped yet; say so and give the Oct 14–16 window.

**Strongest move alongside the evidence:** call her [phone removed]) and ask her to withdraw the dispute with her bank in writing, since she has approved the cards and accepted the date. The $895 is already pulled from the balance, so decide whether press waits until she withdraws.

## 4. Legal brief (summary — not legal advice)

- **Reprint-only remedy is enforceable** if expressly exclusive (UCC 2-719(1)), but it **"fails of its essential purpose"** when reprints keep failing or can't arrive in time, and then the buyer gets refund/damages back (2-719(2)). Write a refund backstop after a second failed reprint into the policy ourselves.
- **Approved proof = express warranty** (2-313): the goods must match it. This is the strongest evidence for "not as described".
- **Consequential damages** (missed events, lost business) can be excluded (2-719(3)); solid for B2B.
- **Magnuson-Moss** applies to consumer goods (wedding invitations, personal stationery), not business cards: label the reprint promise "Limited Warranty", don't disclaim implied warranties for those.
- **FTC Mail/Internet Order Rule (16 CFR 435)** — most relevant to our late-order complaints: we need a reasonable basis for any stated ship time (or ship within 30 days); if we'll miss it we must notify before the date and offer cancel-for-full-refund. No B2B exemption. State that all timelines start at proof approval. Penalties are per violation.
- **NY GBL 218-a** requires a conspicuous refund-policy link; FL and CA posting rules largely exempt custom goods. Link the policy at checkout and we're covered.
- **Card networks:** Visa says the return policy "has no bearing" on not-as-described (13.3) disputes — the proof, photos and replacement offer win those. For cancellation/credit-not-processed (13.7/13.6), the policy only counts if disclosed and accepted in checkout (click-to-accept). Not-received (13.1) needs tracking with delivery confirmation; missing a promised date generally loses. Since Oct 2024, Visa 13.3 cardholders generally must try to return goods first.
- **Don't** add consumer chargeback penalty fees or review-gag clauses (Consumer Review Fairness Act).

Sources: law.cornell.edu/ucc/2/2-719, /2-316; ftc.gov business guide to the Mail/Internet Order Rule; ecfr.gov 16 CFR 435; nysenate.gov GBS 218-A; Visa merchant dispute management guidelines (usa.visa.com); docs.stripe.com/disputes/categories and reason-codes-defense-requirements; stripe.com/blog on not-received evidence.

## 5. Gaps in our own setup

1. **No checkout ToS acceptance is logged anywhere in the DB.** There is no acceptance/clickwrap table on orders (only `sn_handoffs.clickwrap` in Studio Next). The clickwrap described in earlier specs is either not built or not storing rows. Biggest evidence gap.
2. **Proof approvals:** IP/name only recorded on recent button approvals (e.g., Thomas Wood). Customers still "approve" by message (Julia). Production should require the button approval.
3. **Refund page (Sep 4) promises more than our stance:** full refund when unusable and a reprint can't arrive in time; custom goods needn't be returned. Customers can cite this.
4. **ToS (Mar 3) conflicts with the refund page** (60-day non-delivery cancel vs staged cancellation), and the 60 days conflicts with the FTC 30-day / stated-time rule.
5. **Published turnaround times** ("3 weeks, shipping included") are FTC shipping representations with no late-shipment notice process.
6. **"Book a call with Austin" as the refund path is backfiring** — Jordan refused, William booked and was missed, Brandi waited 26 days.

## 6. Recommended ToS / Refund & Reprint Policy changes

1. Proof approval (clickwrap, logged: timestamp, IP, proof version) = acceptance of content, spelling, layout, colour intent.
2. Stated tolerances: screen vs press colour, Pantone/CMYK variance, foil and stock texture, trim/registration, overs/unders ±5%.
3. All dates are estimates that start at proof approval. Optional paid "Guaranteed In-Hand" upgrade whose remedy is refund of the upgrade (or a stated %). Internal: send the FTC delay notice + cancel option before any missed date.
4. Cancellation stages: before proof approval → full refund minus any disclosed design fee; after approval, before production → refund minus documented costs; after production starts → no refund.
5. Reprint is the sole remedy; **if a second reprint fails or can't reasonably cure the issue, refund of the affected items** (keeps the clause alive under 2-719(2)).
6. Claims within 14 days of delivery with photos; refund conditional on return or certified destruction, at our option.
7. Risk passes at carrier hand-off (make refund page match).
8. Customer agrees to contact us first and allow 5 business days before disputing (builds the record; don't charge consumers a dispute fee).
9. Liability capped at order value; no consequential damages (missed events, lost business) — "to the extent permitted by law" carve-out for consumers.
10. "Limited Warranty" label + implied-warranty handling for consumer stationery (wedding, personal).
11. Keep Michigan law/venue with a consumer savings clause.

## 7. Proposed Dispute Defense Agent

Not a perpetual watcher — event-driven:
1. Stripe `charge.dispute.created` (already on the webhook subscription list in the Payments Ledger prompt) + PayPal dispute poll + a daily scan for refund/cancel/chargeback words in customer messages (Concierge check #8).
2. On a dispute: pull the order thread, proofs (with approval timestamp/IP), ToS acceptance row, invoices, shipments + carrier delivery proof, QC photos, consultations, and any customer messages **after** the filing date.
3. Build a timeline + PDF evidence pack, map it to the reason code, and pre-fill the Stripe evidence fields as a **draft** (not submitted).
4. Alert Austin with the deadline, the draft and a recommended action (fight / settle / call the customer). Austin submits.
5. For refund requests that aren't disputes yet: draft a reply within the hour and route to Austin with a "save the relationship" recommendation — no "book a call" as the only path.
