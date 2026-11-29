# Policy: every customer call is hosted by info@printpeppermint.com

Owner: Austin. Set 2026-10-05 ~19:15 Berlin (Cowork), after the Mink Chocolates call (QR-2026-1252).

> "Why was that Google Meet appointment having my personal Gmail as the host? ... I logged in as info@printpeppermint, and then I was a guest ... Since our corporate Google account is the info address, I think I would keep our Google Meet and Google Voice there because all the transcripts are dumping to that drive, which we need to access via MCP."

## What happened
- The Quote Autopilot run of 2 Oct ~21:25 UTC booked Annabel's call with the Cowork **Google Calendar connector**, which is signed in as **austinterrill@gmail.com** (personal). Event `hvj2iqn897rnov1o88q3ksvguo`, organizer = personal Gmail. It never went through our booking system (no `consultations` row).
- Effect: Austin joined as info@ and sat in the waiting room as a guest; any Gemini notes/transcript would land in the personal Drive, not info@'s Drive where the comms sync and MCP read them. (The call was captured by Wispr Flow instead.)
- Our own booking page is fine: its events are created on the info@ calendar.

## The rule
1. **Customer, vendor and team calls are organized by info@printpeppermint.com.** Meet, Voice, notes and transcripts all live on info@.
2. **Agents never create or edit customer events with the Cowork Google Calendar connector** (`mcp__Google_Calendar__*`). It is Austin's personal calendar: read-only use only (checking his free/busy before proposing a time).
3. **How to book:** the Lovable agent command `consultation.book` / RPC `book_consultation_for_customer` (BOOK-AS-INFO-1, sent 2026-10-05, live after Austin publishes). Until it is live: send the customer the booking-page link with the proposed time, or create the event from info@ (Composio Google Calendar connected as info@ only, never the personal account). If neither works in the run, hand the slot to Austin as an Ask; never fall back to the personal calendar.
4. **Personal calendar stays personal.** Austin may keep a private hold on it; the customer-facing event is never there.
5. Replaces Quote Autopilot playbook §12 "create the event on Austin's Google Calendar".

## Why info@ (not personal)
- Transcripts and Gemini notes save to the organizer's Drive → info@ Drive → `customer_conversations` sync + MCP.
- Security separation means personal accounts out of business systems, not business calls on a personal account.
- Customers see the brand, not a private Gmail.
