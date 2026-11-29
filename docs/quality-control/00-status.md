# Quality Control Team — status

Kickoff: `claude/kickoff/quality-control-team-kickoff.md` · numbers/options: `claude/finance/china-rep-kickoff.md` · Hank facts: `claude/finance/hank-dossier.md`.

## 2026-10-05 — steps 1–3 done (drafts, nothing sent)
**Step 1 Discovery (read-only, Lovable DB SELECT):**
- 54 reprints in 2026 (Aug 17, Sep 13). Attribution: vendor_error 34, our_error 8, customer 5, shipping 1, blank 6. Hank 42 overall, 27 of the vendor_error ones.
- **0% have a reason code** (no enum exists; attribution is free text in `order_events` metadata). **17% have a cost** (9/54, $805 production + $220 freight). `order_reprint_facts` has 0 rows; `quality_issues` 5 rows.
- Vendor portal records ack / tracking / cost only. No photos, no first piece, Handy can't log "received". Hank's `final_specs` is filled on 5/350 rows; recent jobs get only a Drive link. No Chinese anywhere, no read-back.
- Gates already in flight (don't duplicate): **PREPRESS-1** (sent 10-05, plan mode: Production Key, vendor change log via `spec_change_orders`, as-built + one photo at ship); **REPRINT-1** (ready, held: `reprint_cases` with attribution + issue codes, **but no cost field**); Concierge gate 4 and Handy "received" (prompt/kickoff only).
- Corrections to the china-rep brief: a **signed cooperation agreement (9 May 2025, PRC law) exists**, only its last page is in Drive; 2 vendor_error reprints were billed despite the free-reprint deal; Hank invoices after 8/4 are missing and only 1 of the 2026 invoices is loaded; $2,800/month still unexplained.

**Step 2:** `claude/quality-control/job-ticket-v1.md`. A bilingual view of the Production Key (not a new spec source), plus read-back and first-piece-per-step photos for review levels 2–3. Test on the next 3 Hank level-2 jobs.

**Step 3:** Google Doc "Hank QA Addendum — draft v1 (2026-10-05)" in Drive › Peppermint Project Archive (id 1xEGdcw62YHZ2iXhkHOe7qs7-cD-bxSPHSfxdhcStebU). It's in Drive because the project was full. One page, EN + 中文, written as a supplement to the 9 May 2025 agreement. Austin to do 4 checks before sending (find full agreement, settle billed reprints, decide clauses 4-end/8/12, strip notes). Reviewed once for Chinese print terms and PREPRESS-LAW consistency; still have Hank or a native speaker read the Chinese.

## Waiting on Austin
1. Find the full 9 May 2025 agreement (and what the $2,800/month paid for).
2. OK to test the job ticket on the next 3 level-2 Hank jobs (who sends: Francis or the orders-autopilot?).
3. Go / edits on the addendum, then he sends it.

## For IDEAS-INBOX (project was full on 10-05, couldn't append)
- Bleed conflict: house-spec says 3 mm, PREPRESS-LAW says 1/16 in (law wins). Fix house-spec.
- Reprint backfill: give the 54 reprints a reason code + cost once the enum exists (`order_reprint_facts` is empty).

## Next (step 4 onward)
- QCT-1 must **extend PREPRESS-1 and REPRINT-1**, not add a third gate: add first-piece-per-step before the run, pre-shipment photo set, reprint **cost + reason enum required**, Handy "received". Check the board and send logs before drafting.
- Then the monthly vendor scorecard; pilot-inspector decision after 4–6 weeks of gate data.
