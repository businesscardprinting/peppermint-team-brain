# Recent refunds review — Oct 1, 2026

The four refunds on the admin "Recent adjustments" card ($1,988 total), checked against Stripe (all status succeeded, final, cannot be reversed) and the order threads. Read-only; nothing changed.

Note: the dashboard shows "requested_by_customer" on all four because that's the Stripe default reason. Only two were actually the customer's idea.

| Date (Berlin) | Amount | Order | Customer | Refunded by | Whose call | Fault |
|---|---|---|---|---|---|---|
| Sep 29 | $485 of $497.25 | PP-2026-0589 | Heather Hill (Evlos Digital, agency) | Austin | Customer | Hers (her client changed business). We kept $12.25. |
| Sep 24 | $558 | PP-2026-0680 | Peter Stamos (Jerome Florists) | Francis | Customer | Nobody — accidental second payment on an old wood-card quote. Real order PP-2026-0620 (gold metal NFC, $595 + $75 vector fee) is paid, proof approved Sep 30, in production. No revenue lost. |
| Sep 23 | $620 | PP-2026-0338 | Aaron Hassler | Bailey | Us | Ours + CLF. Paid Jun 17, approved Aug 14, sent to CLF Aug 15, CLF never acknowledged, ETA Sep 4–8 passed in silence; Aaron chased Sep 21; Bailey cancelled Sep 23 citing design complexity. He's angry ("waited literal months… drop me as a client"). |
| Sep 22 | $325 | PP-2026-0623 | Jacob McComber (Commerx, Calgary) | Francis | Us | CLF printed v1 instead of approved v3; reprint missed his hard conference date (17/18 Sep). |

## Still open
- Jacob's separate shipping charge ch_3UBEvPCaJKTmQmTU09yRxRWQ, $55 USD (CA$79), is NOT refunded. He asked Sep 22 and Sep 25. Refund it — it's owed and is chargeback bait.
- PP-2026-0589 is still status "proofing" and was reassigned to Michael Oct 1 despite the refund. Set to cancelled.
- No CLF costs are logged (production_cost null, no vendor invoices) for 0338 or 0623. If CLF was paid, claim credit for 0623 (their misprint) and 0338 (never produced).

## Recovery angles
- Heather: warm. She said "I'll be back… your work looks fantastic… even with my other clients." Agency with multiple clients — reseller / trade-pricing relationship worth a follow-up.
- Aaron: refund is final, so no chargeback risk. Only win-back is a personal note from Austin, optionally offering to do the gold-foil die-cut version properly via Hank.
- Jacob: refund the $55 with an apology; he's a corporate buyer who may order again.
