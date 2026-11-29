# Override 2026-10-22 ~06:16 UTC (Austin, Cowork): proof auto-approval stays, at 7 days

Austin: "Yes, we need to keep the auto-approve. I think it can be set at 5 days or 7 days. I think that gives them plenty of opportunity."

1. **Auto-approval stays.** It now fires at **7 days** from the latest proof version being posted (was 72 h in `proof_auto_approve_step`, RULES-26-1). We picked 7 because `/how-it-works/proofing` already promises it.
2. **The customer always gets a last warning first:** reminders at 24 h and 72 h, an "auto-approves tomorrow" email at day 6; staff (Austin, Bailey, Francis) alerted at 6.5 days; no auto-approval unless that final warning was sent. A new proof version restarts the clock.
3. **Never auto-approve** with a red text check or an open change request (blockers unchanged).
4. Agent nudges are unchanged: Orders Autopilot still nudges at 12 h and gives the thread owner a personal-chase task at 24 h (Team V2 item 2).
5. Bug this fixes: the "auto-approves tomorrow" email used to go out on day 7, four days after the 72 h auto-approval had already happened.
6. Build: PROOF-AUTO-7D-1 (`umsg_01m5h410h0f97bs5nf58nrgmk2`, sent 22 Oct ~06:17 UTC). The SQL part is live once Lovable saves it; the email ladder ships with the `send-reminders` deploy. Status: `claude/quote-system/QUOTE-TRUST-00-status.md`.
