# Override 2026-11-17 (Austin, Cowork, on Lori Sharp @ Admarc, QR-2026-2085)

Ranks with standing-overrides.md (newest wins). Applies to the Quote Autopilot, Estimating, Reply Responder, Inbox agents and every Cowork chat that quotes.

## 1. Flat spot UV: 500 minimum per name
"For flat spot UV, the minimum is 500 pieces per name or per design variant. We can do raised spot UV."
- Flat spot UV (silk or soft touch): every name or design variant runs at least 500. Never quote 100 or 250 flat. Price it at 500, or offer raised spot UV.
- Raised spot UV runs from 100 per name. When a customer asks for flat under 500, give both options: flat at 500 per name, or raised at the quantity they asked for ("pricing will be a little bit different").
- Self-serve: FLAT-UV-SOFT-1 (sent 17 Nov) adds soft touch 20pt as a paper choice on the flat spot UV page, from 500, with a pointer to raised for smaller runs.

## 2. The old Zendesk inbox is a real inbox
"The same filtering system that we do for the support tickets needs to be happening for anything that comes into the old Zendesk inbox as well."
- Mail to support@printpeppermint.zendesk.com (source=zendesk) gets the same triage → quote/reorder detection → quote flow as info@ Gmail. Code fix: INBOX-LEAD-GUARD-1 item 2.
- Until that ships, agents sweeping the inbox include source=zendesk tickets.

## 3. Known customers are never filed as junk
- A sender with a past order or quote always reaches People. Sender rules match whole words, never fragments (the "dmarc" rule filed lori@admarc.com as system mail). Stopgap row: `inbox_sender_rules` domain admarc.com = allow. Code fix: INBOX-LEAD-GUARD-1 item 1.

## 4. Language defaults to English
"You can make them English by default if there's some weirdness going on with the language."
- If the customer's language can't be read, send in English. Never hold a send over language detection. Customers who clearly wrote in another language still get replies in that language.

## 5. Courtesy discount when our routing dropped the lead
- Lori got 10% off because her first email went to the old Zendesk address and sat. Austin approved this case in chat. Use it as precedent: when our own routing failure left a customer waiting several days, offer 10% (Ask in Needs you if unsure). The Ops Bus money guard blocks "% off" without a recorded approval, so send approved discounts from info@ Gmail and mirror them onto the quote thread.

## 6. Missed-lead sweep, 17 Nov
- The quote detector stalled from about 8 Nov. 21 unanswered leads (9–17 Nov) were brought in as quotes QR-2026-2087 to 2107 (priority high; internal note says to apologise for the slow reply). Excluded: Damien Wright (QR-2026-2082 under another email), Pablo / Kast (QR-2026-2043), GP Fund Solutions (answered from Gmail).
