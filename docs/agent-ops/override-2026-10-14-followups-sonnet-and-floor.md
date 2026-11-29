# Override 2026-10-14 · Follow-ups move to Sonnet · price floor is 2×–2.5×, no $300 minimum

**Source:** Austin, Cowork chat, 14 Oct 2026 ~06:40 UTC. Wins over older playbooks, ladders, charters and the standing-overrides table until it is folded in there.

> "Okay, I approve the change, so please implement it immediately. And I never said we have a $300 profit floor. That doesn't sound right. I just said we should stay at least above times 2 of our estimated cost, or times 2.5. Now let's go ahead and make all the follow-up to be Sonnet, okay? The first one can be Opus, the rest can be Sonnet. Let's do it. I approve. We'll monitor the results over the next week and a couple of weeks."

## 1. Lane split (who owns a quote when)

| Stage | Owner | Model | Schedule |
|---|---|---|---|
| New request, intake, preliminary/first quote, replies **before** `quoted_at` is set | **Quote Autopilot** `trig_01DVsFHELVtc8dbeVP5i6d2f` | Opus | hourly :24 |
| Everything **after** the first quote: follow-ups #1–#4 (incl. #3 by personal Gmail, ladder §3b), every customer reply, objections, step-downs, free kit, call/text requests, lost/close acks | **Quote Closer** `trig_01BG74MJbN16jCC3MAoqT2FH` | Sonnet | hourly :09 |
| Requote, new render, new spec/material, vendor price, negotiation on a deal > $1,000 or tier A | Closer hands to Autopilot (`🤝 Handoff → quote-autopilot` note + agent_inbox_notes to 'quote-autopilot'); Autopilot sends, then hands back (`🤝 Handoff → quote-closer`) | Opus | next :24 run |
| Paid order | Orders Autopilot (unchanged) | | :54 |

Gates: `claude/agent-ops/gates/quote-closer-gate.sql` (new) and `claude/agent-ops/gates/quote-autopilot-gate.sql` (now ignores follow-ups and replies on quoted quotes; wakes on `closer_handoffs`). Both tested 14 Oct.

Rollback: disable the Closer task and restore the Autopilot prompt from the 13 Oct version (steps 0b and 4 ran follow-ups; step 3 covered all replies) and the 13 Oct gate.

## 2. Price floor (replaces the "$300 gross-profit floor")

[line removed: company financials]
- **Target:** price ≥ **2.5×** estimated landed cost (`agent_settings.markup_floor` 2.5).
- **To close an engaged customer:** may step down to **2.0×** estimated landed cost. One discount, max 25% off the quoted price, tied to a yes.
- **Below 2.0×** → Ask in /admin/agents → Needs you (or MAYDAY if the deal is live and urgent).
- No landed cost on file → max 15% off (`max_auto_discount_pct`) and hand to the Autopilot for pricing.

## 3. Open question for Austin

`agent_settings.markup_floors.packaging_volume` = **1.4×**, below the "at least 2×" he stated. Not changed silently. Asked in chat 14 Oct; default if silent: leave 1.4× for packaging volume runs only (it's a separate rule for big packaging jobs).

## 4. Monitoring (Austin: "the next week and a couple of weeks")

Review on **Mon 19 Oct** (blast results + first Closer week) and **Mon 26 Oct** (two weeks):
- follow-ups sent vs due (no missed #1–#4), reply rate, replies answered < 2 h,
- voice spot-check of 10 Closer messages against the Voice Card,
- quotes → paid, step-downs used and their multiple, comped kits,
- Opus vs Sonnet token spend (agent_runs counts, usage page).
If voice slips or deals stall, move the Closer back to Opus with one `update_trigger model` call.
