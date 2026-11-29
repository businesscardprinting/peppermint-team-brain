# RFQ Desk · kickoff (RFQ-DESK-1 → RFQ-DESK-2)

Written 23 Oct 2026 (Cowork, Austin chat, BriteCo Caliber NFC + folder job). Internal only. Builds on RFQ-DESK-1; does not replace it.

## Why (Austin, 23 Oct)
> "If we're going to keep taking these projects and bulk requesting pricing from vendors across the world, in different countries with different limitations, different machines, and different prices, we're going to definitely need a clean way to manage these requests and have an overview of which ones have responded to which project. We need to know if they answered all our questions, if the pricing is right, if the turnaround is right, and if the shipping cost is there, so that we can have all our ducks in a row and, within a quick glance, have an overview and make a decision."
>
> "Get a recommendation from AI on which vendor is going to be the best choice … the best balance between quality, turnaround, and profit maximization. Those are the three metrics that we are optimizing for."

Earlier (22 Oct): "eight vendors replying to one project… empowers us, the humans, to make executive, very quick, and effective decisions."

## Problem today
- ~20 rounds, 425 recipients, one round with 85. Replies arrive as free-text email in ZH/EN, in CNY/USD/HKD/MXN, mixed DDP/FOB/EXW, sea vs air.
- Only 4 of 425 recipients have a landed number. 167 are `unknown`. 13 of 20 rounds lack sent / reply-by / capability.
- Nobody can see at a glance: who answered, who answered *everything*, what is missing (freight? lead time? DDP?), and which vendor wins on quality + speed + margin.
- Real example: PP-CCB-2026-10 (17 vendors, 6 priced): every vendor answered a different subset; landed numbers had to be built by hand in a status doc.
- Multi-part jobs (BriteCo: NFC card + folder + kitting + shrink-wrap) can be split across vendors or done by one; today nothing compares those combos.

## Goal
One screen per project where a human decides in under a minute, with an AI pick that says why. Every number traceable to the vendor's words.

---

## What RFQ-DESK-1 already covers (prompt written 22 Oct, not sent: Lovable out of credits)
`claude/vendor-rfq/rfq-desk/lovable-prompt-RFQ-DESK-1.md`
- `/admin/rfqs` list + `/admin/rfqs/$code` board: tier + freight switchers, landed total and per unit (same formula as the quote page incl. handling), in-hand days, sell ÷ landed multiple chips, cheapest / fastest / best-value badges, Compare 2–4, phone cards.
- `vendor_rfq_offers` (structured offers, any currency + FX snapshot, incoterm, duty, days, raw text, supersede history), `vendor_rfq_events` (audit), `vendor_rfq_offer_landed_v`.
- One-tap Shortlist / Award / Decline / Follow-up draft; award writes `cost_observations`; prospect or red-multiple awards go to Needs you; agents only propose.
- Agent actions `rfq.round_create`, `rfq.record_offer`, `rfq.shortlist`, `rfq.decline`, `rfq.follow_up_logged`, `rfq.award`, `rfq.get_round`, `rfq_board(code)`.
- Quote page RFQ card + "New RFQ round"; firewall tests; fixture preview with PP-CCB-2026-10.

RFQ-DESK-2 below fills the gaps Austin named on 23 Oct. It ships after RFQ-DESK-1 is built and published.

---

## RFQ-DESK-2 scope

### a) Question checklist per round ("did they answer everything?")
- Each round carries a numbered **question list** (`vendor_rfq_questions`), generated from the spec pack + standard set, editable before send. Standard set: unit price per tier · setup/tooling/plates · freight method + cost to the named destination · incoterm / duty · production days · transit days · MOQ · sample / first-article photo + video · payment terms · capability yes/no per spec line · paper/foil brands they can buy (Austin's standing ask) · NNN signed.
- The RFQ email numbers the questions the same way (Q1…Qn, ZH first for China vendors, EN below), so answers map 1:1.
- Each vendor gets a per-question state: `answered` · `partial` · `missing` · `n/a`, with the source excerpt (vendor's own words) next to it.
- **Completeness chip** per vendor (e.g. "9/12 · 75%") and **missing badges** ("missing: freight, lead time"), never colour alone.
- **Follow-up for gaps:** one tap builds a draft that asks only the missing/partial questions by number, in the vendor's language (ZH first + EN). Draft only; agents send from info@ and log it (same rule as RFQ-DESK-1, no platform sends).

### b) "Decision-ready" gate
A vendor offer is **decision-ready** only when all of these are present for at least the main tier:
1. unit price per asked tier (or lot price)
2. setup / tooling (or explicit "included")
3. freight method + cost to the round's ship-to
4. incoterm; duty known (DDP) or estimated
5. production days + transit days → in-hand date
6. MOQ
7. sample / first-article proof answer (photo + tap/QC video yes/no)
8. payment terms
9. capability yes/no on every spec line (one "can't" = knock-out for that option)
10. NNN status (signed / sent / refused)

Board shows a check per item; the round list counts "decision-ready: 3 of 8". AI scoring (d) only ranks decision-ready offers; partial ones show as "needs answers" with the gap list.

### c) Overview grids
- **Per project grid** (top of `/admin/rfqs/$code`): rows = vendors, columns = `sent · acked · priced · complete · declined · silent`, days since sent, last vendor message time, reply-by countdown ("2 d left" / "overdue 1 d"), completeness %, next action ("nudge due", "ask Q4, Q7", "ready").
- **Vendor Inbox** (`/admin/rfqs/inbox`): cross-project feed of every vendor reply not yet entered as an offer or checked off, newest first, grouped by round, with "Record offer" / "Mark checked" / "Open thread". Plus an "overdue" lane (no reply past reply-by) and a "nudge due" lane (Austin's rule: nudge ~every 4 h before a client call, otherwise per round cadence).
- Phone: grid collapses to one card per vendor with status pill + completeness + next action.

### d) AI recommendation card (quality · turnaround · profit)
Runs server-side when a decision-ready offer is recorded or changed, or when a human taps "Re-score". Shows at the top of the board.

**Scores (0–100 each, every input shown on tap):**
- **Quality**: vendor grade history (`vendor_directory` grade, past `feedback_events`, reprints / quality cases on orders they made); factory vs trader (`viability`, licence 生产 scope, dated line video received); QC promises in this offer (first-article photo + tap video, production proof, card-1 hold); comms (reply speed, answered-all %); first job = prospect → capped at 60 unless a paid test passed.
- **Turnaround**: in-hand date vs the quote's need-by date (or the round's target). Meets with ≥ 3 working days slack = 100; meets tight = 70; misses = knock-out unless no one meets it.
- **Profit**: sell ÷ landed multiple at the quote's tiers (weighted to the recommended tier) and gross $ per order; ≥ 3.0× = 100, 2.5× = 75, 2.0× = 40.

**Composite** = weighted sum. Default weights **quality 40 / turnaround 25 / profit 35**, editable per round (slider, logged as an event).

**Knock-outs (never recommended):** can't do a spec line · trader/agent when a factory offer exists · multiple < 2.0× (or the category floor) · misses need-by when another vendor meets it · CLF (standing rule) · vendor `dropped/paused`.

**Output:** pick + runner-up + one paragraph "why" + top risk + what to confirm before award (e.g. "ask for dated line video"). Written in plain English, internal only. It is a **proposal**: award stays a human tap (prospect / red still route to Austin's Needs you per RFQ-DESK-1).

**Model + cost (rule 10/12):** our own API key, cheapest model that holds quality: Claude Haiku tier by default, Sonnet tier only if Haiku's rationale fails QA in testing. Never Opus. Scores are computed in code; the model only writes the rationale and risk from the computed numbers (small prompt).
- Per run: ~5–7k input + ~500 output tokens ≈ **$0.01 (Haiku) / $0.03 (Sonnet)**.
- Volume: ~20 rounds/month × ~12 re-scores ≈ 250 runs ≈ **$3/month Haiku, ~$8/month Sonnet**. Daily cap 50 runs; debounce 10 min per round.
- (Prices are estimates; check the current model price sheet when the build lands.)

### e) Auto-intake of vendor replies
- Gmail reply on a logged RFQ thread (`vendor_rfq_recipients.thread_ref`) → server-side parse (Haiku tier) into an **offer draft** + per-question answers + language/currency detection → appears in Vendor Inbox as "Draft from email: confirm". A human (or the RFQ agent) confirms with one tap; nothing becomes a live offer unconfirmed.
- Cost: ~400 vendor replies/month × ~$0.01–0.02 ≈ **$4–8/month**. Server-side code path, no recurring Claude chat tokens.
- Reads the Gmail thread through the existing inbound mail path; attachments (PDF/XLSX quotes) parsed as text where possible, else flagged "see attachment".
- Later (not in DESK-2): vendor self-entry of offers in the vendor portal; platform-sent RFQs with reply-to tokens (Supplier Desk spec, `claude/finance/factory-direct/supplier-desk-spec.md`).

### f) Multi-component rounds (kits)
- A round can have **components** (`vendor_rfq_components`): e.g. C1 NFC card, C2 folder, C3 kitting (insert card into folder), C4 shrink-wrap / pack, C5 data encoding.
- Each offer is tagged with the components it covers (a vendor can quote C1 only, or C1–C4).
- The board adds a **Combos** view: one-vendor-does-all vs best split (e.g. card from vendor A + folder from vendor B + kitting at the US hub), each with landed total, in-hand date (slowest leg + inbound to the kitting point), handoffs count (risk), and the composite score. Split combos add a handling line for the extra leg and a "two vendors to coordinate" risk flag.
- Kit fields: who kits, where, per-unit kitting cost, pack-out (shrink-wrap per kit, master carton count), per-kit weight for freight.

### g) Data model deltas vs RFQ-DESK-1 (additive, no FKs, `vendor_*` hub rules)
- `vendor_rfq_questions`: `id, round_id, seq int, key text (std key or 'custom'), text_en, text_zh, required bool, component_id uuid null`.
- `vendor_rfq_answers`: `id, round_id, recipient_id, question_id, state text CHECK (answered|partial|missing|na), value jsonb, excerpt text, source text CHECK (form|agent|email_parse), confirmed_by text, created_at`.
- `vendor_rfq_components`: `id, round_id, code text (C1…), label, qty_per_kit int default 1`.
- `vendor_rfq_offers` + `component_codes text[]`, `decision_ready bool` (computed by trigger/function from answers + offer fields).
- `vendor_rfq_scores`: `id, round_id, recipient_id, combo jsonb null, quality int, turnaround int, profit int, composite int, knockouts text[], weights jsonb, rationale text, risk text, model text, cost_cents int, created_at`.
- `vendor_rfq_rounds` + `need_by date`, `score_weights jsonb default {"quality":40,"turnaround":25,"profit":35}`.
- `vendor_rfq_recipients` + `nnn_status text CHECK (none|sent|signed|refused)`, `acked_at timestamptz`, `last_vendor_msg_at timestamptz`, `completeness_pct int`.
- `vendor_rfq_intake_drafts`: parsed email drafts awaiting confirm (`recipient_id, gmail_message_id, parsed jsonb, status pending|confirmed|discarded`).

**New agent actions:** `rfq.questions_set`, `rfq.answer_record`, `rfq.followup_gaps` (returns draft text by language), `rfq.score` (re-score; propose only), `rfq.intake_confirm`, `rfq.components_set`. All staff-only, all logged in `vendor_rfq_events`.

### Firewall (unchanged, extended)
- All of it is internal. Vendor names, costs, multiples, scores, countries and freight routes never reach a customer page, email, PDF or the vendor portal.
- Customer identity is never stored on RFQ rows or sent to vendors (render-time "First name @ Company" only). Austin allows customer artwork (rasters) in RFQs (22 Oct).
- AI rationale text is internal; the scoring prompt carries no customer name or email.

### Acceptance criteria
1. On a 15-vendor round, a human sees within 5 seconds: who replied, who is decision-ready, what each is missing, cheapest / fastest / best composite.
2. Tapping "Ask for gaps" on a vendor produces a ZH-first draft listing only the missing question numbers.
3. A pasted or parsed reply fills per-question answers; completeness updates live.
4. The AI card names a pick, runner-up, why, top risk; every score opens to its inputs; knock-outs listed.
5. Kit round shows one-vendor vs split combos with landed + in-hand + score.
6. Weights slider re-ranks without a model call (rationale refresh is a separate tap).
7. Firewall + RLS tests pass; fixture preview renders light/dark at 1440 and 390 px.
8. Daily model cap and per-run cost logged; month-to-date AI cost visible on the board footer.

### Fixture (preview only, no real vendor names)
Round `PP-BRC-2026-10` · "NFC watch-protection card + 5×7 folder kit", tiers 100 / 250 / 500 / 1,000, ship-to Detroit MI, need-by +28 days.
- Components: C1 metal-PVC hybrid NFC card (mirror gold under matte black, laser-cut text) · C1b wood NFC card · C2 10×7 folder, half-fold, 16pt black uncoated, gold foil, card slits · C3 kitting · C4 shrink-wrap · C5 unique-URL encoding from CSV.
- 8 fixture vendors: "Fixture Card Co 1–4" (C1/C1b/C5; two also C2–C4), "Fixture Paper Co 1–2" (C2), "Fixture Metal Co 1" (C1 only, trader flag), "Fixture Hub US" (C3/C4).
- States: 3 decision-ready, 2 partial (missing freight / missing lead time), 1 declined (can't do mirror gold), 1 silent past reply-by, 1 prospect.
- Linked fixture quote with sell prices so multiples show green / amber / red; one combo wins on composite, one on price only.

---

## Rollout
1. **Austin adds Lovable credits** (money gate) → send RFQ-DESK-1 as written, inside the 06–12 UTC DB window → review → Austin publishes.
2. Backfill live rounds into offers (PP-CCB-2026-10, PP-BRC-2026-10 BriteCo, PP-BADGE, PP-GBX) by `rfq.record_offer` so DESK-2 has real data.
3. Write the RFQ-DESK-2 Lovable prompt from this kickoff (lovable-prompt-architect skill), send, review, publish.
4. Switch RFQ listeners/agents from status docs to `rfq.*` actions; status docs keep only decisions and links.

## Open decisions for Austin (default if silent)
1. **Score weights**: quality 40 / turnaround 25 / profit 35. *Default: as written.*
2. **Model for rationale + intake**: Haiku tier on our own key, ~$10–15/month total incl. intake, capped 50 runs/day. *Default: yes.*
3. **Auto-intake confirm**: human/agent one-tap confirm before a parsed offer goes live. *Default: confirm required (no auto-live).*
4. **Trader rule**: traders allowed only when no factory can do the spec. *Default: yes (matches "manufacturers only").*
5. **NNN as a hard gate**: NNN signed required before a first live order, not before quoting. *Default: yes (Factory Direct rule).*
6. **Kitting location default**: vendor kits when the card vendor also makes the folder; else US hub. *Default: yes, compare both in Combos.*
