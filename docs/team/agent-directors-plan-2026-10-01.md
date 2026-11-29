# Peppermint Agent Directors — Team Plan (2026-10-01)

Living doc: https://claude.ai/code/artifact/96546a6c-fe9b-4696-a7a5-e51125df02ca

Where the "how do I repurpose my team now that agents do the work" answers live:
- 2026-09-30 — `claude/workforce-intel/00-kickoff-2026-09-30.md` (+ 01–05): data-backed profiles of Austin, Francis, Bailey, designers; agent roster; "My Agent" cockpit idea; telemetry + legal flag.
- 2026-10-01 — this plan (living doc above): lanes, risk tiers, training, metrics, 90-day rollout.
- 2026-10-03 — added "Version 2: agents run, humans coach" (after The short version), "Accounts and access" and "Calls and meetings" (after Guardrails).

## Version 2 (Austin, 2026-10-03) — the current direction
- Default flips: agents run every lane end to end ("no-touch"); humans coach by correcting and grading; one Dispatcher agent above the team does triage, assignment, reminders (= the Ops Task Router design, `claude/lovable-prompt-ops-task-router-whatsapp-2026-09-29.md`).
- Refinements: every thumbs-down carries a reason chip + ideally the fix; auto-measure what data can show, humans grade only taste/precision/tone; only qualified graders' grades count for training (pricing = Austin; creativity = Austin, Beatriz; precision/files = Everton, Aurora, Michael; tone/customer burden = Austin, Bailey; vendor handoff = Francis); "no-touch" = auto with hold window, money/vendor files/public content keep gates until earned out; weekly loop turns repeated corrections into rule edits the lane owner approves.
- Scorecard dimensions: pricing accuracy, quote conversion, design creativity, design precision, file cleanliness, communication clarity, low customer burden, proof revisions, vendor handoff, vendor/fulfilment comms.
- Build kickoff: `claude/kickoff/agent-feedback-scorecard-kickoff.md`.

## Version 1 summary (2026-10-01; tiers, cadence and training still apply)
- Each person owns one lane and directs its agents: Francis = order pipeline; Aurora = prepress; Everton (Tom) = proofs/artwork rebuilds; Beatriz = design output + content; Bailey = EU fulfilment + follow-ups; Austin = platform, pricing, vendors, strategy. Mike's role TBD.
- Risk tiers: 0 Austin-only (Lovable, Supabase/Stripe, pricing rules, vendors, refunds); 1 human approves every item; 2 human spot-checks 1 in 5; 3 autonomous + logged. Promotion after 50 clean runs.
- Cadence: daily 15-min approval queue; weekly 30-min lane review with Austin (not Tuesday); monthly tier promotions + action-log audit.
- 4-week training: Craft (by hand) → Delegate → Correct → Build.
- Metrics are outcome-based, never AI usage. Incentive idea: quarterly bonus pool tied to gross margin growth + bonus per agent built (check with tax advisor / employment lawyer).
- 90-day rollout: Foundations Oct 5–Nov 1 (Francis + Aurora first) → Delegate Nov 2–29 → Build Nov 30–Jan 3.

## Accounts & access (2026-10-03; Austin is signing people up)
- Everyone gets their own Workspace user on printpeppermint.com: Business Starter (~$7/user annual) for Francis, Michael, Beatriz, Everton, Aurora; Business Standard (~$14) for Bailey (Meet recording + Gemini notes). No shared info@ login, no inbox delegation; customer mail flows to the ticket system.
- Google Voice + Meet only for Austin and Bailey (Austin decided 2026-10-03): Voice Standard ($20/user), 214 number → ring group of the two.
- Others need Google only for sign-in (Claude Team) and the shared-drive archive; daily work is in the admin panel, customer files live on the quote/order, proofs are approved by button (the old "Drive link by email, reply to approve" flow is retired).
- Move the Drive archive from info@'s My Drive into shared drives (Production Archive, Customer Files, Brand & Content, Admin & Finance = Austin only). Shared drives are on Starter since Sept 2024.
- Zendesk: export all tickets into the admin panel linked to customers, then cancel; no Zendesk seats.
- Claude Team Standard seats ($20 annual / $25 monthly, 2-seat min, Cowork included), separate org from Austin's own Claude; shared "Peppermint Team" project; connectors limited to their own Google; never Lovable/Supabase/Stripe.
- Password manager for vendor/carrier logins that lived behind info@.
- Approx. $200–250/month total before Zendesk saving. Open: can Starter + Standard seats be mixed on the account; Mike's lane.

## Calls & meetings capture (2026-10-03)
- Already built: customer_conversations (699 texts, 37 Meet consults, 69 Voice call notes linked) synced every 2h from info@ Gmail (see claude/comms-hub/01-build-status-2026-10-01.md).
- Changes: keep consults organized by info@ with Bailey as co-host (notes save to organizer's Drive) — test on next consult; Google Admin routing rule copying gemini-notes@google.com + gemini-call-notes-noreply@google.com mail from any user to the ingest; replace 2h Claude sync with Apps Script push every 5 min (zero tokens). Voice Standard = summary/next steps only; full auto transcripts need Voice Premier ($30).
- DECIDED 2026-10-03: no Whereby, no video replay. Meet + Gemini notes/transcript covers what Austin needs. Artwork a customer shows on a call → screenshot/still on the quote, or ask them to upload it.
- APPROVED 2026-10-03: customer-facing consultation recaps in the customer portal (summary, decisions as spec list, next steps, transcript, share with a colleague, customer-safe redaction, first ~20 human-checked). Build spec in `claude/kickoff/portals-harmonize-and-view-as-customer-kickoff.md` section 4.
- Later option: Quo (ex-OpenPhone) for calls/texts with API + webhooks + AI summaries (Business $23/user, free porting) — simpler than the Twilio plan.

## Related kickoffs written 2026-10-03
- `claude/kickoff/portals-harmonize-and-view-as-customer-kickoff.md` — customer portal clean-up (priority), View as customer, consultation recaps, then vendor + Handy portals.
- `claude/kickoff/b2b-order-portal-kickoff.md` — strategy: should the logged-in portal become the ordering portal (print.com style).
- `claude/kickoff/agent-feedback-scorecard-kickoff.md` — feedback capture, grader authority, scorecard, Monday rule-proposal loop, Dispatcher.
- Pricing posture (category + buyer size) → `claude/pricing/pricing-posture-v1.md`, wired into the Quote Autopilot task 2026-10-03.

## 2026-10-05: Version 2 confirmed by Austin; roster and setup
- Austin: "Version 2 is how we're going to do it": fully autonomous, no-touch as the goal; humans coach, grade, comment; a Taskmaster agent above the team.
- **Team:** Bailey = creative account rep (a mini Austin): consultations, paper/foil/paint advice, live chat, and taste grading (Studio concepts, renders, logos/monograms, proofs and layouts, AI video/social campaigns with Austin). Francis = order pipeline exceptions, vendor handoff, live chat. Tom Everton + Aurora = prepress designers grading every AI proof/vector on the Review Desk within 24 h, fixing what fails, designing when needed. **Beatriz has left; Michael is inactive.** Austin only: Lovable, Cowork, Stripe.
- **DB:** `feedback_grader_authority` updated 5 Oct: Beatriz removed; Bailey added for design_creativity, design_precision, render_creative, render_form (she already had communication, customer_burden). Beatriz's `designer` role removed 5 Oct.
- **Gates:** proofs and vendor packages already go out right after the Pressman pass (PRR-1b, 4 Oct). Asks carry a default + deadline. Money, source files and Austin-only areas never on a timer.
- **Standing overrides** top block "Team V2" (5 Oct): roster; item 2 rewritten on Austin's instruction ("proofs within 20–30 minutes, not 2 hours"): proofs and packages go out right after the Pressman pass, speed targets (quote 30 min, proof v1 30 min with the vector build in parallel, proof v2 30 min, unapproved-proof nudge at 12 h and personal outreach at 24 h), humans still make things (Tom/Aurora creation, repair, vectorization, design; Bailey clean-up, creative work, closing quote threads); "Our take" layouts; concept marks when there's no logo.
- **Training docs:** `claude/team/training/{bailey,francis,tom-everton,aurora}.md` (speed targets and hands-on work added 5 Oct). **Emailing them was blocked by a safety check on sending from info@:** Austin to OK it explicitly or forward them himself.
- **Taskmaster: LIVE 5 Oct.** Scheduled task `trig_01XMYn2du69huXuDEtoHXhXV`, hourly at :17 (cloud, email only). Plan email per person within 3 h of shift start, reminders against the speed targets (same item at most every 4 h, 5 per person per day), answers staff replies from the docs and DB, escalates to Austin on the Team card. Spec `claude/team/taskmaster/00-spec.md`; tune it there. WhatsApp next.
- **Accounts:** daily work in the admin, so Google is optional: Bailey Business Standard + Voice; others Starter only if they need the Drive archive. Password manager for all. Staff don't use Cowork.
- **Zendesk mining plan:** `claude/zendesk-archive/01-knowledge-mining-plan.md` (blocked on Zendesk API token).
- Side ideas logged in IDEAS-INBOX (Studio concept marks, Zendesk mining, Bailey social lane, Drive search in admin, Beatriz/Michael offboarding, PRR-2 timer (dropped), foil 0.3 mm test, finished-vector fast lane, 30-min targets on the Ops Bus, Taskmaster on WhatsApp).
