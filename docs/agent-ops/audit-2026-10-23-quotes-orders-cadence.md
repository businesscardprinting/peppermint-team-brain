# Audit 2026-10-23 · Quote Autopilot, Quote Closer, Orders Autopilot, prepress: speed, human feel, cadence

Asked by Austin, Cowork, 23 Oct 2026 ~21:00 UTC. Data: Lovable DB (`quote_requests`, `quote_messages`, `order_messages`, `orders`, `proofs`, `agent_runs`, `agent_wake_log`) for 14 Sep – 23 Oct 2026, plus the scheduled-task list. Rules that came out of it: `claude/agent-ops/override-2026-10-23-pace-like-a-person.md` (top block of standing-overrides).

## 1. What the numbers say

**Customer reply on a quote → our next reply** (bursts within 30 min counted once)

| Week of | Replies | Median wait | 80% answered within | Inside 1 h | Over 12 h | Mostly answered by |
|---|---|---|---|---|---|---|
| 21 Sep | 33 | 15.9 h | 64 h | 3 | 21 | people |
| 28 Sep | 111 | 1.4 h | 17.5 h | 39 | 24 | people, Autopilot starting |
| 5 Oct (hourly runs) | 151 | **0.9 h** | **3.4 h** | **87** | 15 | Autopilot |
| 12 Oct (cuts from 15 Oct) | 141 | 1.6 h | 8.6 h | 56 | 24 | Autopilot → Closer |
| 19 Oct (Closer 2×/day) | 122 | **3.9 h** | **10.7 h** | **16** | 21 | Closer |

**Order threads, same measure:** 0.9 h median (5 Oct week) → 3.0 h → **4.7 h** this week; 18 order messages this week have no reply yet.

**New request → first quote:** median 15–17 h in September (people), 1.6 h (28 Sep), **0.8 h** (5 Oct, hourly), 1.8–1.9 h since the cuts; 80% within ~6 h. Still far better than September, but the 30-min target in standing overrides (Team V2) is missed.

**When customers write (UTC, last 21 days):** replies and new requests both bunch 14:00–01:00 UTC (US 9 am–9 pm Eastern). 02:00–11:00 UTC is quiet. The old Closer slots (13:09, 21:09) left most of the US afternoon waiting 4–8 h, and anything after 21:09 waited until 13:09 the next day.

**Does speed sell?** Not proven by our own data, and I'm not going to pretend otherwise:
- Share of quoted requests paid within 4 days: 21% (21 Sep), 24% (28 Sep), **17%** (5 Oct, the fastest week), 17% (12 Oct).
- The fastest week didn't convert better because volume tripled with the preliminary-quote-first rule (more, lower-intent leads), so the mix changed.
- Reply-speed buckets vs paid: <1 h 26%, 1–4 h 29%, 4–12 h 16%, >12 h 31% (the >12 h group is mostly September repeat customers answered by people). Too few rows to separate speed from intent.
- **What is proven:** ready buyers wait. Tonight: Amir @ Palram wrote "Confirmed" 13 h ago; Georgia's save-the-dates "looks great… otherwise we're set" 5 h; Jesse @ Crafthammer "what's the foil option look like?" 5 h (Austin's matte-gold case exactly); Kat @ Spirit of America asked if the logo is upside down 7 h. None of them was waiting on cost or on Austin.

**Prepress / proofs:** healthy. Paid → first proof median 1.2 h (5 Oct), 4.7–5.0 h since the cuts; only 1 order paid 2–21 days ago sits in proofing without a proof (the rest without proofs are self-serve/quick-ship orders that shipped). Plate Room is mostly a one-query quiet gate.

**Revenue context:** 88 paid orders from quotes in 28 days, average $778, median $548 (~3 a day).

## 2. Why ready buyers waited (it's mostly not cost)

1. **File guard trips on email signature images.** The Ops Bus blocks a send while customer files are "unopened" (`image001.png`… in signatures count). The Closer's lean card never told it how to open files, so it handed off or skipped: 8 blocked Closer sends in 9 days, 15 guard mentions. Amir's "Confirmed" (7 signature images), Georgia's envelope swatch, Kat's screenshot.
2. **One-voice rule over-reached.** The card said skip if *any staff post in the last 6 h*. Austin's Cowork requote at 16:20 stopped the Closer answering Jesse's 16:57 question at 21:09. The protocol itself only means "after the customer's latest message".
3. **Two-step relay.** 50 Closer → Autopilot handoffs in 9 days. Each waits for the next Autopilot slot (up to 4 h) on top of the Closer gap (up to 16 h). Many were quick answers that didn't need Opus.
4. **Two runs a day can't meet our own clock.** Standing overrides set a 2 h target / 8 h max for customer messages; 2 Closer runs a day make the median ~4 h and the tail 11 h+.
5. **Promises made on Austin's behalf.** Mark @ Legends Memoirs (RPP-2026-0551) was promised the reprint cost and a gold chip photo four times since 6 Oct, each tied to an Ask that went stale; each miss was followed by another apology and another date. His last message (22 Oct): "PLEASE no more broken promises". MAYDAY Ask `53460fc8` is pending in Needs you.

## 3. Human-feel tells found
- **Bursts:** 11 follow-ups #1 went out in the same minute (13:23 UTC, 23 Oct); Resend rate-limited the batch.
- **Duplicate:** QR-1541 got two identical #1 follow-ups at 13:23 and 13:24.
- **Instant replies at 3 am customer time** are possible under "no quiet hours"; the new cadence keeps follow-ups to 14:09 and 20:09 UTC (US mid-morning and late afternoon) without changing that rule for replies.
- **Short brush-offs to real questions:** the 15–70 word cap made thorough answers impossible; now up to ~120 words when they asked something, with the proof attached.
- **Stale prompt text:** both Autopilot prompts still say to add "Assisted by AI" (retired 17 Oct; the standing overrides win, but it's noise). The Quote Autopilot only reads `override-2026-10-1*.md`, so the 20–23 Oct override files weren't in its read list (now pointed to from the standing-overrides top block).

## 4. Changes made tonight (23 Oct ~21:50 UTC)

| Task | Was (UTC) | Now (UTC) | Runs/day | Model | Est. $/day (±50%) |
|---|---|---|---|---|---|
| Quote Closer `trig_01BG74MJbN16jCC3MAoqT2FH` | 13:09, 21:09 | :09 hourly 13–23, plus 01:09, 07:09; follow-ups only at 14:09 and 20:09 | 2 → 13 | Sonnet | ~$3 → ~$8 ($6–12) |
| Quote Autopilot `trig_01DVsFHELVtc8dbeVP5i6d2f` | 03, 07, 11, 15, 19, 23 :24 | 03, 07, 13, 15, 17, 19, 21, 23 :24 | 6 → 8 | Opus | ~$18 → ~$22 ($18–27) |
| Orders Autopilot `trig_01NPTHSuL3znJ92A2BoCcjaw` | 06, 11, 16, 21 :54 | 06, 13, 17, 21 :54 | 4 → 4 | Opus | ~$20, unchanged |
| Plate Room `trig_01UDsqfz4CGCXgjzcotQqgs3` | 06, 11, 16, 21 :56 (2 min after Orders) | 07, 14, 18, 22 :26 (30 min after Orders) | 4 → 4 | Opus | ~$1–3, unchanged |

- **Net: about +$9/day (range +$5 to +$15), ~$270/month.** Monthly at the midpoint: Closer ~$240, Quote Autopilot ~$660, Orders ~$600, Plate Room ~$60. Estimates use the 15 Oct per-run figures in `claude/ai-spend/00-status.md`; there is no per-run cost meter, so check the weekly AI spend after 7 days.
[line removed: company financials]
- **Closer prompt:** hourly cadence, 20-minute dwell, pacing, open files + JOURNAL `saw` step, quick answers answered directly, voice v3 sign-off, no promises on Austin's behalf, 12 messages / ~35 tool calls per run.
- **Closer card** updated (§2 one-voice, §2.7 files, §2.8 pace, §3 length and sign-off, §5a quick answers, §8 no promises).
- **Rollback:** `update_trigger` with the old cron in the table (Closer old prompt is in this chat's history and the 15 Oct override).

## 5. Next, cheaper and better: fire on replies instead of polling (needs Austin)
The waker (AGENT-WAKE-2, `/api/public/hooks/agent-wake`) has run every 10 min since 15 Oct in **observe-only** mode: tokens are set for all four lanes, it logs `observed_needs_claude`, and it never fires. Two reasons it can't just be switched on:
1. The Closer gate says "needs Claude" on 96% of checks because follow-ups are almost always due, so firing on it would run the Closer every 30 min.
2. Firing is not coded; it's a Lovable change to `src/lib/agents/wake.server.ts` (server code, needs a publish).

**Proposal WAKE-FIRE-1** (draft, not sent): fire the Closer only on a *new customer reply or inbox handoff* that is 20+ min old, 45-min cooldown, 13:00–02:00 UTC; fire the Quote Autopilot on a new request or Closer handoff, 60-min cooldown; follow-ups stay on their two fixed runs. Then the hourly Closer timer drops back to 3 safety runs a day. Expected: replies 20–60 min after the customer writes, and fewer runs than tonight's hourly schedule on quiet days. Cost: Clef shadow calls already run (capped); fires bill the same subscription.

## 6. Open items for Austin
1. **Mark @ Legends Memoirs (RPP-2026-0551):** approve his own numbers (~$70 for 48pt + ~$70 gold edges) and shoot the gold chip photo, or tell Bailey to. MAYDAY Ask `53460fc8` in Needs you.
2. **WAKE-FIRE-1:** go / no go (section 5).
3. **Reprint/goodwill under ~$200 where the customer quotes a number we gave earlier:** a default (honour it after 24 h of silence) would stop most "only Austin can confirm" loops. Pricing rule, so it's yours.
