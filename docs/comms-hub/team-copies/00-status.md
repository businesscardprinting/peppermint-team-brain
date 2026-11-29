# Bat-signal alerts → team: status + RULE

**Updated 15 Oct ~15:00 UTC (Cowork).** RULE (Austin, 15 Oct; wins over the 13 Oct MAYDAY-to-three and 14 Oct lists-to-Francis overrides): Francis and Bailey are first responders on every owner/MAYDAY alert, split by lane (Francis: orders, vendors, print files, shipping, payments; Bailey: proofs, art, quality, Review Desk rules, quote threads; MAYDAY → both). Austin only gets what they escalate, unclaimed MAYDAYs after 60 min, and Austin-only gates (publish, Stripe, pricing, new vendors, money, source files) in one daily digest. Agents push the lane owner, not Austin. No alert may say only "Ask. Needs a person to review it."

## Shipped
- DB: `owner_receives=false` (Austin's Telegram copy off). Rollback: set true; backup table `bat_signal_config_backup_20261015`.
- DB: Bailey added to `team_mirror` (email now; Telegram once she sends her username).
- DB: closed overtaken Asks f3410be3 (Mac Studio / Sonnet switches: done 15 Oct) and 7540817d (Curator: live 14 Oct) + their signals.
- Lovable: BATSIGNAL-ROUTE-2 `umsg_01m4zxtn30ez2ta0cf6ktfa2gw` (build only): lane split, Need-Austin button, 60-min MAYDAY escalation, daily Austin-gate digest, no generic titles, stale re-ping 72 h, FYI auto-close, 10-day stale close. **Built 14:17 UTC, 48 tests pass, build green, not published.**
- Earlier: BATSIGNAL-TEAM-1 live (Francis email copies, 12/day cap).

## Review of Lovable's 5 notes (Cowork, 15 Oct ~16:30 UTC, live DB check)
1. Telegram: confirmed neither Francis (@kabukibrothers pre-registered) nor Bailey (no username) is linked. Email only until they press Start.
2. CORRECTION: Lovable said "most of the 85 stale ones" close on first run. Wrong. 85 = open stale *alerts*. Open cards = ~111, and **0 are older than 10 days today** (oldest 5 Oct). First run closes the 10 email-desk FYI cards (safe: dismissed never cancels a campaign) + ~4 cards crossing 10 days today; then ~6–17/day roll off through 25 Oct. Not a mass close. Max escalations on one alert: 413.
3. "Default applies" is wording only. Pick put to Austin: change the line to "closed after 10 days, nothing was done by this close; the owning agent's own deadline default already ran or it lapsed". Don't auto-execute defaults (some are money).
4. Generic brief source = DB trigger `agent_commands_brief_fill` (e.g. 2 cowork-storefront cards from 10 Oct). Pick: small migration in ROUTE-2b to fill from payload summary/project.
5. Vague names: 12 open cowork* cards. cowork-austin ones are Austin's own decisions (Cloud Run hire, AI billing, 0681 chargeback $920, 0589 refund) and would land on Francis. Pick: cowork-austin → Austin's 08:00 gate digest; every Cowork chat posting a card sets `payload.lane` (francis|bailey|austin) or `austin_only`.
- GAP while unpublished: owner_receives=false is already on, so Austin's Telegram gets no bat-signal MAYDAYs at all until ROUTE-2 is published (escalation lives in ROUTE-2). Publish soon, or set owner_receives back to true until then.

## WhatsApp (asked again 15 Oct)
- Composio's WhatsApp toolkit wraps Meta's official Cloud API: it needs the same WABA + number + token that failed before. Not a shortcut.
- Option A (pick for the TEAM): linked-device gateway (Whapi.Cloud, flat monthly per number, QR scan like WhatsApp Web). Posts into normal WhatsApp groups, replies via webhook. Unofficial: ban risk sits on the linked number, so use a spare number, never Austin's personal or the customer 214 line. Team-only, never customers.
- Option B (later, CUSTOMERS): Twilio WhatsApp self sign-up on a Twilio number (no WhatsApp Business app; Facebook login creates the account). Templates for business-initiated messages, per-message fees, Groups API max 8 people in business-created groups. Fits the Twilio SMS/10DLC plan.
- Waiting on Austin: yes to a Whapi trial + a spare number. Default if silent: Telegram stays the alert pipe.

## Pending
- Austin: publish ROUTE-2; answer picks 3–5 (default if silent by Mon 19 Oct: picks as written go out as ROUTE-2b, build only).
- Francis: link Telegram (bot link in /admin/agents → Team copies). Bailey: send her Telegram username.
- Write this rule into standing-overrides.md once the project has room (size cap; write refused 15 Oct).

## Next step
After publish: check `bat_signal_log` routes by lane, then email Francis + Bailey a 3-line how-to (I'm on it / Done / Need Austin). If Austin says yes to WhatsApp: WA-TEAM-1 Lovable job adds a `whatsapp` channel to `team_mirror` (Whapi send + webhook → same per-line inbox notes as Telegram).
