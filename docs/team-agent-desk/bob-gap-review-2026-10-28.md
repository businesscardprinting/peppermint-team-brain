# Bob vs Cowork · case review SP-15744 (Adam Frommelt @ Aurifil) · 28 Oct 2026

Owner: Team Agent Desk lane (`claude/team-agent-desk/00-status.md`). Written by Cowork at Austin's request: "My goal is for him to be as powerful and effective as Claude Cowork is on my desktop… quoting, proofing, print-ready files, image renders, production simulation, logic choices, spec choices… It should be getting better and smarter over time."

## 1. The same request, two tools

Austin asked Bob (on `/admin/orders/SP-15744`) to look up the specs, price a reorder at current rates, find the old proof and artwork, and queue it for review.

| | Bob (04:19–04:23 UTC) | Cowork (05:00–05:40 UTC) |
|---|---|---|
| Runs / model / cost | 5 runs, Sonnet 5.5, **17¢** | 1 session, Opus 5.5 (more, but one session) |
| Order history found | 2 orders (SP-15354, SP-15744) | **4 runs since 2022**: 14870 emboss (failed, mirrored deboss on the stamp side, reprinted free as thermo), 15084 ($214.83, underbilled), 15354 ($349), 15744 ($384) |
| Spec | "PMS 2995 U + Black" | **PMS Neutral Black U** (not process black), back **blank and flat** (they hand-stamp names), Process Cyan U edge |
| Proof and art | "No connection to Drive, Zendesk or the archive" | Approved proof `15084_Proof_v001.pdf` (public link) + art files, from the Zendesk archive → Drive |
| Price | First "I won't guess a number", then $585 after Austin pushed, built by **stacking add-ons** and an invented **1.7–1.9× markup** | Cost book method (no stacking): landed ≈ $250 @500 → $625 (2.5×), ladder 250/500/1,000 |
| Address | "Please confirm the address with him" | Already saved in his account at 00:20 UTC ("Chicago HQ", Bradley Mitchell, Aurifil) |
| Customer | Nothing drafted | Quote sent 05:28 UTC with the proof link and one question |
| Vendor | Nothing | Hank price check VQR-2026-0305 |
| Friction | "I can only requote the quote I'm on" ×3; Go card on a free action; tried to create a duplicate quote | — |

Also: the Quote Autopilot (Opus, scheduled) had already priced QR-2026-1656 at the same $625 at 04:46. Bob never surfaced that, and the Autopilot's draft asked "which names go on this run?" (there are no names on the card).

## 2. Why Bob fell short (root causes, in order of impact)

1. **Reach, not intelligence.** The answers lived in places Bob can't open: the Zendesk archive (on Austin's Mac only), Google Drive, and the legacy `SP-` orders, whose `items`, `total` and `shipping_address` are empty in our DB. Cowork won because it could read the archive, not because it reasoned better.
2. **No canon.** Bob doesn't carry the pricing method (cost book without stacking, rule 14 customer bands, category floors 2.5× / reorder 1.8×), so it refused to estimate, then invented a markup below every floor. It also doesn't know the production rules (thermography vs emboss on a blank back) or the precedent rule ("repeat what printed and shipped").
3. **Record-bound tools.** Change cards, requotes and Apply only work "on the page I'm on". Austin was on the order, the work was on the quote: three dead ends in four minutes.
4. **Doesn't read what's already there.** It missed the customer's saved address, the live chat (Austin had replied at 04:17), and didn't come back when the Autopilot posted the price 25 minutes later.
5. **No learning loop.** 206 staff runs in 14 days, **0 thumbs up, 0 thumbs down**. Austin's correction "we do guess numbers all the time" exists only in a chat bubble. Nothing makes Bob better tomorrow.

Cost is not the constraint: $8.27 for all 206 runs in 14 days (5 people).

## 3. Function by function (what the team asks Austin for)

| Function | Bob today | Gap | Fix |
|---|---|---|---|
| Quoting / estimating | `cost_book_lookup`, `create_staff_ai_quote`, `requote_this_quote` | won't estimate; no bands/floors; record-bound | `estimate_price` tool (§4b); canon (§4a); unbound records (§4c) |
| Reorders / precedent | 2 SP orders, no files | legacy history invisible | `legacy_history(email)` + Drive search (§4e) |
| Proofing | `revise_layout`, `proof_draft` (Opus) | can't fetch the last approved proof | same as above; "start from precedent" step |
| Print-ready files | `preflight_file` (58 uses, its best tool), `request_files` | no path from an old Drive/archive file to a package | `legacy_history` returns file links → preflight → PR package |
| Renders / production simulation | `generate_image` (NBP), `edit_image` | no render recipe or production physics in context | canon pack carries the render bar + production rules |
| Spec / logic choices ("this build over that one") | general knowledge | no house rules, no precedent | canon pack + precedent first |
| Vendor | none | can't ask Hank | `vendor.request_quote` as a draft card (exists on the Ops Bus) |

## 4. The build (STAFF-ASSIST-11, prompt drafted, not sent)

a. **Canon pack.** Table `staff_ai_canon` (topic, body, source, updated_at), read through one tool `brain_lookup(topic|query)`. Seeded with: pricing method (cost book, rule 14 bands, floors, ladder, rounding), production rules, precedent rule, firewall, voice card, source-file rule. Cowork's nightly brain sync upserts rows when Austin makes a new rule, so a rule change needs no Lovable build.
b. **`estimate_price`.** Runs the cost-book method from `claude/pricing/cost-book-lookup.md` (best-match median, nudge toward p75 for missing processes, never stack), applies the customer band and category floor, returns landed range + 100/250/500/1,000 ladder + confidence. Never refuses. Low confidence → also offers a `vendor.request_quote` draft card.
c. **Any record from any page.** Every record tool takes an optional record number; the page chip is the default, not a lock. Go cards only for customer-facing sends, spend over 25¢, and money moves.
d. **Fuller `get_record`.** Customer → saved addresses (with dates), last login, live chat, every quote/order with internal notes and Ops Bus commands from the last 72 h (so it sees the Autopilot's work).
e. **Legacy reach.** `legacy_history(email)` over a new staff-only table built from the Zendesk archive (one row per legacy order: date, ticket, specs, price, ship-to, Drive proof/art links, archive file names). Plus a read-only Drive search on info@.
f. **Lessons loop.** `propose_lesson` whenever a staff member corrects Bob → `staff_ai_lessons` (draft) → Austin approves on /admin/ai-usage → injected next run. One-tap 👍/👎 after every finished run.
g. **Escalate up, not out.** Judgment-heavy steps (estimate, spec choice, proof revision) route to Opus; everything else stays Sonnet/Haiku. When Bob still can't do it, it hands the brief to the Quote Autopilot or a Cowork lane with an ETA, and tells the person when to look.

**Run cost estimate** (Austin's cost rule): today ~4¢/run. With canon + Opus on estimate/spec steps (~1 in 3 runs at ~25–35¢), about **$2–3/day, $60–90/month** at current team volume, inside the $300/month team cap. Build ≈ 25–35 Lovable credits. No new cron.

## 5. The data job (needs Austin's OK, $0 AI tokens)
Build `legacy_customer_history` on the Mac from `zendesk.db` (regex, no AI): per customer email, each legacy order's ticket, date, spec lines, price, ship-to, Drive links and attachment names. ~10k quote threads and ~16k legacy `SP-` orders. Upload to Lovable as a staff-only table (RLS: admin roles), no files. This is customer PII leaving the Mac for our own DB, so it's Austin's call (his 24 Oct decision was "local first, upload after analysis").

## 6. Can Bob match Cowork?
For the team's daily jobs (reorders, estimates, spec calls, proofs, file checks), yes, mostly: §4 closes the reach and canon gaps, which were 80% of this case. What stays with Cowork and the scheduled lanes: multi-hour investigations, anything on Austin's Mac, new vendors, pricing-rule changes and Austin-only gates. Bob's job there is a clean handoff, not a dead end.

## 7. How we'll know it's working
Replay set: this case plus the next 19 times Austin goes to Cowork for something the team could have asked Bob. Score Bob monthly on: found the history, priced inside the band, right spec, no dead ends, minutes to a sendable result. Target: 15/20 by end of November.
