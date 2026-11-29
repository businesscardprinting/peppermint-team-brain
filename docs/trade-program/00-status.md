# Trade Program: status (updated 2026-10-13 ~15:40 UTC)

Decision doc (Claude Docs): https://claude.ai/code/artifact/ed46adb1-ec07-4fe6-92c2-bdab2ed8eed1, "Trade Program: Go / No-Go"
Customer segments doc (trade vs House Accounts etc.): https://claude.ai/code/artifact/a0829e54-b03c-4af9-b9a7-7289ae5f26ba
Copy (emails + member handbook): `claude/trade-program/welcome-pack.md` · Build brief: `claude/trade-program/lovable-prompt-TRADE-2.md` · Studio side: `claude/trade-program/trade-studio-spec.md`

## 2026-10-13 ~15:40 UTC: blind banner on welcome kits was a false positive (Austin chat, Nicole @ Handy)
- **What happened:** Nicole saw "BLIND SHIP · WHITE LABEL · NO PEPPERMINT BRANDING" on PP-2026-0808 (Corinne @ Altar'd) and PP-2026-0805 (Ridge Dyal @ Bristol Printworks) right after saving tracking. Both are $0 `trade_welcome` sample kits going to the member's own address. `orders_trade_blind_force` flips every trade member's order to blind + white label on any `status` update, so the shipped update tripped it. Kits went out Peppermint-branded, which is correct.
- **Done:** Nicole answered (Gmail `1a135d1ad7a51bf7`, cc Francis): keep labels, pink box fine, leave samples in; a real blind order shows the client's return address and has no Peppermint box, inserts, samples or return address; banner with no return address = hold and email us. Ridge emailed on 0805 (msg `454fcdd8`): kit is branded on purpose; asked for his blind-ship return name/address/phone and whether an unbranded client sample kit would help. Orders Autopilot owns his reply (`agent_inbox_notes` `30797e8e`).
- **Not done:** clearing the blind flags on 0805/0808 (permission check refused; cosmetic now, both shipped).
- **Pending:** TRADE-BLIND-3 gains items 6 (blind decided before packing, never flipped at ship time) and 7 (one plain "Ship as" line on every Handy/vendor portal order). Detail: `claude/command-center/inbox/2026-10-13-trade-kit-blind-banner-nicole.md`. Austin to decide on an unbranded client sample kit (pick: kits stay branded for the member's own hands; build a plain-box, logo-free client kit only once 2+ members ask).
- **Next step:** Ridge's answer → save Bristol Printworks ship-from; send TRADE-BLIND-3 (items 1–7) in the next 06:00–12:00 UTC quiet window.

## 2026-10-13: blind ship live, first block on a real order (Austin chat)
- **Shipped (live):** TRADE-BLIND-2 (commit `436490bb`, published with the 12 Oct batch): trade orders forced blind + white label, vendor release refused without the member's ship-from, Handy/vendor checklist + label photo before "shipped", unbranded shipping emails.
- **First hit:** PP-2026-0803 (Corinne @ Altar'd, her own studio cards) blocked at release; Francis confused by the vendor-worded banner. Not a bug. Team emailed the explainer + fix (Gmail `1a133dc213024766`): Francis fills the Blind shipping card with Corinne's own address and releases.
- **Pending:** all 4 active teams (Altar'd, Bristol Printworks, Brandgelize, Instacre8tion) have no ship-from. Austin to rule on self-use and welcome kits (blind or branded). TRADE-BLIND-3 fixes queued, not sent (freeze): `claude/command-center/inbox/2026-10-13-trade-blind-ship-francis.md`.
- **Next step:** Austin's self-use verdict → standing-overrides; send TRADE-BLIND-3 once the freeze lifts; collect ship-from at approval.

## 2026-10-09: Austin, margin-first check (Claude chat)
Rule written: `claude/agent-ops/override-2026-10-09-trade-margin-first.md`.
- **Stacking check (DB functions read, 9 Oct):** `trade_stamp_quote` sets one discount only; if a staff % is larger it keeps that and applies 0 trade, never both. `_trade_quote_pct` checks every option and quantity against landed × 2.4 and lowers the % per quote. Promo codes, first-order offers, closing discounts and review credits are replaced by trade (AGENTS.md). **No stacking in the code.** The remaining risk is human/agent: a trade quote priced lean before the % (now forbidden in the override).
- **Margin by product type (18 months, costed lines, landed incl. freight):** foil/emboss/edge cards n=74 median 2.65x, 41% under 2.4x; plain cards n=18 median 2.58x; letterpress n=6 2.50x; metal/NFC/wood n=6 2.90x; packaging/labels n=5 2.41x. Average trade % the floor would have allowed at those prices: 6–8%; about a third of jobs would get 0%. The floor already varies the discount by product and job.
- **Gaps found:** (1) built tiers are 10/12/15%; Austin described 5/10/15% (open, pick 5/10/15); (2) `unchecked_cap_pct` 10% applies when a quote has no landed cost: propose 5%; (3) members could be confused when the floor gives 0% on a lean job: show "trade price applied" vs retail on each quote; (4) 3 teams now `active` (backlog approved), 1 application `new`.
- **New direction approved:** suggested client pricing + unbranded reseller marketing kit in the member space (TRADE-3, not written yet).

### Needs Austin (default if silent by Fri 16 Oct)
1. Tiers 5/10/15% (thresholds unchanged)? Default: switch to 5/10/15.
2. Unchecked cap 10% → 5%? Default: 5%.
3. TRADE-3 scope (kit + suggested pricing + "why this %" line on quotes): default: write it and send after the TRADE-2 publish.

## 2026-10-07: Austin, "program v2" (Cowork trade chat)
Austin: applications are coming in and "going into the ether"; wants an approval + management panel, auto-approve "for now", a welcome/onboarding pack, a free sample pack as a $0 order (marketing expense), discount that scales with volume decided "unemotionally" from the numbers, visible trade tagging on quote requests so we price a bit tighter, a gamified ladder (not 4over-cheesy), coaching with Austin and the designers, Easter eggs that make members feel part of a secret designer club, and no new admin burden. "It could be something we retire eventually."

### What was actually wrong (found 17:20 UTC)
- Applications were **not lost**: 3 rows in `trade_applications`, all `new` (Instacre8tion 72, Brandgelize 52, Altar'd Weddings & Design 58, the last submitted today 16:13 UTC through the new form).
- Nobody saw them: Trade isn't in the admin sidebar; the new-application notification is filed as `fyi` (bell only, not Needs you, no Telegram); `auto_approve_min_score` is never read by any code.
- Also: new members with no orders don't see the trade card on portal Home; the progress bar reads hard-coded defaults; `trade_tier_for_user(uid)` leaks other users' tier; admin uses `window.prompt/confirm`; no member detail view; quotes still have no landed basis, so the floor guard never runs.

### The numbers (Lovable DB, 12 months, costed non-reprint orders, n=99)
[line removed: company financials]
- Realized markup on landed cost incl. freight: **median 2.52×** (p25 1.70×, p75 3.24×); 2.09× in aggregate (big orders run thin). Before freight: median 3.02×. 31 of 99 orders under 2×.
- Read: retail already leaks margin (freight, closing discounts, stacking). Trade must not add to that, so the protection is a **hard floor on landed cost, not a small %**. Trade accounts are priced at their normal band (2.8–3.5×, standing override 2026-10-05), then the tier % applies, clamped at **2.4× landed**. At a 3.0× band: 10% → 2.70×, 12% → 2.64×, 15% → 2.55×. At 2.8×, 15% clamps to 2.4× (≈14.3%). Gross margin never below ~58% before card fees.
- Why it's still worth it: one designer sending 5–10 jobs a month at the $530 median is $30–60k a year from one relationship. The 12% tier costs about $640 a month on $5.3k a month, less than paid acquisition of 10 separate retail customers.

### Program v2 (decided by Claude per Austin's "you decide"; Austin can change any number in /admin/trade → Settings)
| Weight (tier key) | How | Rate | Perks |
|---|---|---|---|
| **32pt** (`trade`) | approved (auto) | 10% | sample kit on us · 20-min intro call · client view links · blind ship · Ask the Studio · the Back Room |
| **48pt** (`trade_plus`) | $2,500 paid T12M (own + hand-off orders) | 12% | + priority in quote queue · 2nd kit/yr for a client pitch |
| **64pt** (`partner`) | $10,000 T12M | 15% | + quarterly 30-min session · first look at new materials · named studio contact |
- "Your account gets thicker as you grow." Paper weights instead of bronze/silver/gold; on brand, real products.
- Standard (cart) items capped at 10%. No stacking with promos (better of the two). Partner 3% quarterly credit **removed** (15% is all in). Referral credits (Smartpress-style) parked to phase 2.
- Weights only move up during the membership year; staff review at yearly re-verification (avoids 4over's monthly up/down frustration).
- **Auto-approve ON** at score ≥ 40 unless own-use risk is high; held ones raise a Needs you item with "my pick: approve at 32pt" and **auto-approve after 48 h** if nobody acts. Spam/test/duplicates ignored. Undo (pause, no email) for 14 days.
- Welcome kit: member claims it in the portal → existing comped-kit path, `comp_reason='trade_welcome'`, `cost_center='marketing'`, $0 order, own cap 25/month (not the estimating cap of 10). Estimated $13 US / $30 intl each.
- Coaching without admin load: one 20-min intro per member via the existing /book availability (64pt: quarterly); async "Ask the Studio" threads (agents draft, one business day); Back Room content curated in Settings.
- Easter eggs: member number + CSS member card whose edge thickens per weight with a foil sheen, first-visit mint confetti, tier-up animation, anniversary line, hidden "Est. {year}" deboss on hover.
- Reseller tools: clients list from `end_client_name`, reorder per client, **client view links** `/c/:token` (member's logo, no Peppermint name/prices, optional client price, print-to-PDF). Market research: no competitor ships this well (MOO sends physical proofs; SilkCards' white-label is still "coming soon").
- "Your clients are yours": we never market to or contact a member's clients; client contacts get routed back to the member.

### 2026-10-07 19:45 UTC: TRADE-2 built (not published)
- Commit `ed20101f`, 41.9 credits, 34 trade tests pass. Verified by SQL: weights 32/48/64pt at 10/12/15% ($2.5k / $10k), `trade_floor_multiplier` 2.4, auto_approve on (min 40, 48 h), welcome_kit (cap 25, marketing), `teams.trade_member_no`. 0 active teams; applications still `new` (nothing approved or emailed from preview).
- Lovable found quotes already store our cost per option and quantity (Quote Autopilot fills it), so the floor works on day one. Clamp check: 3.0x → 15%, 2.8x → 14.28%, no cost → 10%.
- **Already live (edge function, no publish needed):** cart checkout now caps every cart line at 10% (it could only lower discounts).
- Not built or not tested: 6 Back Room entries (editor empty), image upload in Ask the Studio, client-safe raster conversion on client view, browser pass at 390/1280 px signed in, real auto-approve and kit claim (both need live).
- **Austin's own test application** ("Penis Love Studios", score 4) was found held and would have auto-approved after 48 h. Marked `is_test` by hand. **TRADE-2b sent** (`umsg_01m4by6hs3fnntx0vbhenaz6zs`): 48 h default only for score ≥25 and not `decline`; <15 or joke → spam; our own domain/staff → test. Answered Lovable's two questions: 15% is all in (trade + hand-set); keep the "Assisted by AI" line.
- **Next:** Austin publishes (after TRADE-2b) → smoke test; Back Room entries need writing; the 3 real applicants approve on the first sweep after publish.

### Market composite (research 2026-10-07)
VistaPrint Advantage $59.99/yr, up to 25% cards / 20% most items (cut from 40%); MOO Reseller $149/yr, % undisclosed, account manager; SilkCards Pro free, 40% own cards, white-label "coming soon"; 4over secret-algorithm levels + annual resale-cert check; Smartpress points (10% back at $10k/yr) + free swatch book; Minted planners 25–35% via codes + free kits + order-count tiers; Helloprint 2–8% by spend; Sticker Mule refuses reseller pricing; Jukebox none (corporate terms only). Table stakes: auto account-level rate, blind ship, portal, rep, loyalty ladder, sample kit. Peppermint's edge: specialty know-how, client-branded digital views, published simple tiers, same-day custom quotes.

### Build
- **TRADE-2 sent** 2026-10-07 ~17:45 UTC, BUILD only, `umsg_01m4bq41d1ej2vx4n9tf95qj9k`, queued behind PRFILES-2 (running) and PRFILES-2r. Covers: config v2, real floor (replaces TRADE-1c: `landed_cost_cents` + clamp), auto-approve + Needs you + 48 h default, rebuilt /admin/trade (Overview, Applications, Members + drawer, Settings + Back Room editor) in the sidebar, TradeBadge on quote list/pipeline/detail and orders, agent context fields, member space `/dashboard/trade`, client view `/c/:token`, welcome kit, 6 emails, handbook page, `/trade` "What members get", `src/lib/trade/AGENTS.md`.
- **Backlog applicants** (Instacre8tion, Brandgelize, Altar'd): 9 Oct check shows 3 applications `approved` and 3 teams `active`.
- Earlier builds: TRADE-1 (`d2cb30d`) and TRADE-1b (`b0c924a`) live.

### Next steps
1. Austin answers the 9 Oct Needs-Austin items (or defaults apply 16 Oct): then update `sn_config.trade_program` tiers and `unchecked_cap_pct`.
2. Austin publishes (with the other queued builds, in board order) → smoke test: apply as a test studio, see auto-approval, open member space at 390/1280, claim kit (then cancel the test order), make a client view link and check it has no Peppermint name.
3. Write TRADE-3 (reseller kit, suggested client pricing, "why this %" on quotes); send after the TRADE-2 publish.
4. Quote Autopilot: write `landed_cost_cents` on every trade quote (rule in override 2026-10-07); price at retail band before the % (override 2026-10-09).
5. Review and publish the 6 seeded Back Room entries (agent or Austin).
6. Studio V3 / agent-desk lanes: Trade Studio job still pending (see trade-studio-spec).

### For IDEAS-INBOX (project near capacity; not appended to the 45 KB inbox this run)
- **Monthly "Trade Studio Hour"** group session (one-to-many coaching; Austin demos one finish combo, members bring projects). Scales better than 1:1. Idea, Austin decides cadence.
- **Physical member card that gets thicker:** mail a letterpress member card at join (32pt) and a thicker one at each tier-up. High delight, small cost, a little admin. Idea.
- **Referral credits between designers** ($50 each after the referred studio's first paid order), Smartpress-style. Phase 2, needs a credit ledger.
- **Net 15 terms at 64pt** by invitation after 6 months of clean history. Idea, money gate.
- **$199/yr membership** at day 90 (already planned) could become "Trade Studio" access + 48pt from day one.
- **"Send my client this paper"** button on trade quotes: one unbranded raster of the chosen paper/finish plus a one-line description (9 Oct, Austin's example). Part of TRADE-3.

## History
- 2026-10-05: GO, max 15%, no fee at launch, $199/yr later, Smartpress-style credits, account-level pricing (no codes), self-use policing, Trade Studio direction. TRADE-1 + 1b built and published. Two September applications held for 1b.
