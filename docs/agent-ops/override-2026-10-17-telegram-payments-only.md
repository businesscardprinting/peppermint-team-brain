# Override 2026-10-17 (Austin, Quote Autopilot chat): Telegram = payment confirmations only; Hank isn't blocking us; metal pricing review; Quote Autopilot 6×/day

Newest rules from Austin, 17 Oct 2026 ~08:00–11:00 UTC. Fold into `standing-overrides.md` on the next full rewrite (the project was full when this was written).

## 1. Telegram bot: payment confirmations only
"I want to stop these Mayday Telegram messages. They're bothering me. I only want payment confirmations to come through that bot like it used to."
- No agent, job or Lovable feature sends anything to Austin's Telegram except payment confirmations (`pp2_ledger_bell` → `payment_alerts` → stripe-webhook drain). MAYDAYs and Asks go to `/admin/agents` → Needs you (and a phone push from scheduled tasks when truly urgent), never Telegram.
- Done 17 Oct: `agent_settings.bat_signal_config` got `mayday_claim_minutes=5256000` + `owner_telegram='payments_only'` (backup `bat_signal_config_backup_20261017`); 30 future `bat_signal_log` rows (`austin_gates_digest`, `detail.suppressed=true`, to 16 Nov) stop the daily gate digest. Rollback: `update agent_settings set bat_signal_config = bat_signal_config - 'mayday_claim_minutes' - 'owner_telegram' - 'owner_telegram_note';` and `delete from bat_signal_log where event='austin_gates_digest' and detail->>'suppressed'='true';`
- Permanent: Lovable TELEGRAM-PAYMENTS-ONLY-1 (`umsg_01m54dvec4ft0bymsznp4kk6zf`, build only). **Austin publishes before 16 Nov**, when the stopgap rows run out. Any prompt that adds a Telegram send to Austin fails review.

## 2. Vendor RFQ emails
- Hank has NOT blocked us (23 replies in 7 days, no bounces). The failure is our own `notify-vendor-quote` 401 (staffAuth `requireAuthenticated` ignores `x-cron-secret`). Fix: VRFQ-AUTH-FIX-1 (`umsg_01m54ff9avfs1sh4af1yp743n7`, build only; also adds `vendor.retry_notify` and checks why Hank can't see PP-0793/0800 in the portal). Until published: hand-email every RFQ from info@ to Hank and set `sent_at` + `email_message_id` on the VQR row.

## 3. Metal / NFC / plastic pricing
- Smart-card margin guard bugs fixed by SQL 17 Oct (material by field, not by the word "steel"; one plastic maker per option; plastic no longer escapes the guard; hybrid thickness; `_sc_core` execute revoked from public/anon/authenticated). Backup `smart_card_guard_fn_backup_20261017`.
- Proposed ladders (Ask `44adb49a`, default from Mon 19 Oct 12:00 Berlin): hybrid NFC 5 $345 · 10 $395 · 25 $495 · 50 $750 · 100 $1,195 · 250 $2,195; steel NFC 5 $350 · 10 $395 · 25 $575 · 50 $825 · 100 $1,250 · 250 $2,750; plastic NFC 25 $475 · 50 $495 · 100 $525 · 250 $695. Public pages ($229@25 hybrid, $149@25 plastic) are ~1.2–1.4× landed and stay until Austin OKs a site update.

## 4. Cadence (amends `override-2026-10-15-scheduled-task-cuts.md` §3)
- Austin, 17 Oct: "let's do 6 runs a day." Quote Autopilot (trig_01DVsFHELVtc8dbeVP5i6d2f) now runs at 03:24, 07:24, 11:24, 15:24, 19:24, 23:24 UTC (was 4×/day). Budget: +2 Opus runs/day, mostly quiet ~5-call gate checks, about +$1–2/day (~$30–60/month). Prompt updated the same day (no more "hourly", Closer stall = no row in 13 h, Telegram rule, hand-email RFQs).
- Quote Closer stays 2×/day (13:09, 21:09 UTC); Austin fires it by hand when needed (done 17 Oct 07:53).
