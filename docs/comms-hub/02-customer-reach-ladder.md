# Customer reach ladder (proof nudges and "we need you" moments): status 2026-10-06

## Why (Austin, 6 Oct)
Unapproved proofs stall production. Customers miss the proof email (busy, spam), come back after the due date asking "where's my thing", and blame us. Austin wants a backup direct channel that meets each customer where they are: WhatsApp if they use it, a plain SMS that dings, and if that's ignored, a friendly automated call ("Hey Robert, your proof has been sitting there for 48 hours…"). Goal: show we're on top of it and keep the line moving.

## What shipped today
- **Test of the site's own mail → GV relay:** blocked by design. The email dispatcher logs relay addresses as `suppressed · sms_relay` (email_send_log 07:16 UTC, test to Pooneh ST-260930-083). Nothing reached her. We kept that guard on purpose.
- **Known-good path:** a reply from the info@ Gmail to the `…@txt.voice.google.com` address arrives as a text from (214) 702-8404 (Victor, 5 Oct).
- **GV-RELAY-1 sent to Lovable** (`umsg_01m4819yzde4rbwxnzz8859rz9`): admin ticket "Send text" → edge fn `send-gv-text` → Apps Script as info@ → Gmail reply → SMS. Apps Script: `claude/comms-hub/gv-relay-apps-script.gs`.
- **Austin step (≈3 min):** create the Apps Script as info@, set `RELAY_SECRET`, deploy as web app (execute as me, access anyone), paste URL + secret into Lovable's secure form. The secret was given to Austin in chat; it is not stored in project docs.

## Limit of Google Voice (why it's short-term)
The relay address only exists after the customer has texted us. GV can't start a text to someone who never texted in, has no API, and automated use risks the account being flagged. So proof nudges to the whole customer base need a real messaging provider.

## Proposed ladder (needs Austin's OK on provider + consent wording)
| When (since proof sent) | Channel | Notes |
|---|---|---|
| 0 h | Proof email + portal | as today |
| 24 h | Email nudge | from Austin, plain |
| 36 h | SMS (or WhatsApp if they've used it with us) | short, link to the portal approve page |
| 48 h | Second text | "holding your production slot" |
| 72 h | Friendly automated call (voice agent), voicemail if no answer | only with call consent; business hours, customer's time zone |
| 96 h | Human (Bailey/Francis) + order flagged | STALL-1 lane |

- Channel preference per customer: learn from where they reply; stop the ladder the moment they approve or reply anywhere.
- Quiet hours by customer time zone; max one touch per day per channel.
- Also used for: ship date moved, missing file, payment link, delivery exception.

## Provider recommendation (pending)
- **Twilio** for SMS + voice + WhatsApp in one API. US business texting needs A2P 10DLC brand + campaign registration (vetting takes days to weeks), so **start registration now** even before building. Option later: port the 214 number from Google Voice into Twilio so customers keep one number.
- Consent: add an SMS/call opt-in line at checkout and in the portal (an `apply_sms_consent_event` function already exists in the DB; check what it covers). Automated/AI-voice calls to mobiles need prior consent under US rules; keep calls informational only, never sales.

## Next
1. Austin deploys the Apps Script; first live "Send text" test on ST-260930-083 (Pooneh).
2. Austin picks provider (Twilio default) and OKs starting 10DLC registration.
3. Then: REACH-1 Lovable job (ladder engine on top of STALL-1 signals, channel preference, consent capture).
