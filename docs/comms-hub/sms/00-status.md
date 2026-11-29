# Customer SMS via Twilio (SMS-1) · 00-status

Opened Fri 13 Nov 2026, Austin: "Twilio Setup ... make it happen dude". Folds into COMMS-1. Related: `claude/comms-hub/team-chat/00-status.md`, `claude/comms-hub/phone-capture/00-status.md`, PHONE-1, memory `areas/whatsapp-sms-comms-hub`.

## Found (13 Nov)
- Austin already has an **active Twilio account** under austin@printpeppermint.com (Twilio mail since 2015; legal-terms notices Apr 2026). Account type/numbers not yet seen (needs the Composio connection).
- Site already has Twilio senders coded (reply-responder owner SMS, concierge alerts) waiting on `TWILIO_ACCOUNT_SID / TWILIO_AUTH_TOKEN / TWILIO_FROM_NUMBER`. None set.
- Consent: `SmsConsent.tsx`, `sms_consent_events` (18 opt-ins: 7 phone_capture, 7 settings, 4 consultation), `profiles.sms_opt_in*` trigger.

## Route picked: verified toll-free number (not 10DLC)
- Print Peppermint = Texas sole proprietorship. Toll-free verification accepts SOLE_PROPRIETOR without a business registration number (since 17 Feb 2026 a BRN is required for every other business type). With an EIN we file as PRIVATE_PROFIT instead (stronger, fewer ID checks).
- Why not 10DLC: sole-prop 10DLC = 1 number, low daily caps, campaign fees + vetting; standard 10DLC needs an EIN anyway. Toll-free verification has no campaign fees.
- Toll-free numbers can't text US/CA until verification is approved (typically days to a few weeks). Needs a paid (non-trial) Twilio account.
- Cost: number ≈ $2/mo + per-segment fees + carrier fees. Customer texts are low volume (a few a day) → expected well under $20/mo.
- Not reusing the 214 Google Voice line now (porting = no time, per Austin Oct). The new toll-free number becomes the customer text line; 214 stays until we switch.

## Sent
- SMS-1 Lovable build (`umsg_01m79wzh15eegv45863z5nygc8`, 13 Nov ~07:35 UTC), BUILD only, switch OFF. See send log 2026-11-13.

## Pending · Austin
1. Finish the Composio Twilio connection (secure form, Account SID + Auth Token).
2. Answer: does Print Peppermint have an EIN? (Default if silent: file as sole proprietor, no BRN.)
3. Add the three Twilio secrets in Lovable when its secure form asks (or Claude fills them via Lovable once number exists — never in chat).
4. Publish SMS-1 once built.

## Next step (Claude, once connected)
1. Check account is paid, list existing numbers.
2. Buy one US toll-free number (≈$2/mo), create a Messaging Service, set inbound + status webhooks from SMS-1's report.
3. Submit toll-free verification via API: use case "order and proof updates, replies to customer messages", opt-in = checkbox at checkout/quote/portal + /sms-terms URL, sample messages signed "— Peppermint Team", ~1,000 msgs/mo.
4. Add Austin's mobile as test number, send one test after publish. Switch stays off until verification approves.
