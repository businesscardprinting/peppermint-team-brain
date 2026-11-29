# Team chat (replace WhatsApp for internal real-time talk) · 00-status

Opened Thu 12 Nov 2026 (Austin chat: "dedicated chat for internal team communication"). Folds into COMMS-1 (cockpit lane, January). Related: `claude/comms-hub/team-copies/00-status.md`, `claude/mobile-pwa/00-status.md`, `areas/team-desk`, `areas/whatsapp-sms-comms-hub`.

## Austin's ask (12 Nov)
- Internal real-time chat is WhatsApp today. Unsure if that's short/mid/long term: build our own (Slack-like), use Slack, or an AI-agent-forward tool.
- Goal: one bird's-eye view. Agents can scan every channel and silo so every customer issue/quote/project gets one unified answer. Disconnected channels create duplicates and stale info.
- Must work well on mobile, worldwide.
- (12 Nov, follow-up) Asked whether to push through Meta approval for WhatsApp Business, or use an easier connector (Composio-like / Buffer-like).
- (12 Nov, ~22:10 UTC) Connected WhatsApp in Composio. Priority: agents **reading** his existing chats (team, vendors, customers) on demand, instead of him copy-pasting or screenshotting; sending tasks/reminders is secondary.

## Composio WhatsApp test (12 Nov, 22:14 UTC)
- Connection `whatsapp_ovinia-obey` ACTIVE (Meta user Austin Terrill).
- Bound WABA `1421734339383274` "Peppermint": account_review_status **PENDING**, business_verification_status **not_verified**.
- WHATSAPP_GET_PHONE_NUMBERS → **0 numbers**. So nothing can be sent yet; no test message attempted.
- Even when finished, the official API **cannot read existing chat history** (no history endpoint): it only receives new incoming messages via webhook, only for chats on that new business number. It will never see his personal WhatsApp chats with Bailey, Francis, Hank, Handy or customers.
- Composio also lists **TimelinesAI** (not connected). TimelinesAI links an existing WhatsApp number by QR and exposes list chats / read history / send, plus its own MCP. This matches the "suck the text over" ask. Pricing per seat (1 seat = 1 connected number): Starter $35, Pro $49 /mo; 10-day free trial, no card. Note: syncing **past** history from the phone is listed "coming soon"; messages sync from connection onward. Unofficial QR link → ban risk sits on the linked number.

## What already exists (checked live DB 12 Nov)
- Customer side is mostly unified in Lovable: `customer_conversations` (1,263 rows) indexes quote/order threads, tickets (Gmail mirror), live chat; consultations sit under Conversations (ADMIN-NAV-4). Twilio SMS groundwork (PHONE-1, 18 SMS consent events); Twilio account / 10DLC not done.
- Staff ↔ agent: Team Desk / "Ask Peppermint" (`team_messages`, 184 total, 16 in last 7 days).
- Alerts: Peppermint Desk PWA push live — 4 people with devices registered, ~2,900 pushes logged. Telegram bot = Austin's bat signal.
- Per-order team threads with @mentions exist (order/quote internal notes).
- **The gap:** human↔human talk (team group chats, Hank, Handy) still lives in WhatsApp, invisible to agents and unlinked to jobs.

## WhatsApp research (12 Nov)
- Official API (any provider: Meta direct, Composio, 360dialog, Twilio, WATI) **cannot run normal team groups**. Groups API = Official Business Account (green tick) only, max 8 participants, invite-link only, per-message billing.
- No Meta "App Review" needed for our own number. The blocker is business verification / WABA + registering a number. That's the **customer** path (January, COMMS-1).
- QR-linked tools for reading existing chats/groups: **TimelinesAI** (in Composio, own MCP), **Periskope** (MCP, groups-first), Whapi.

## Recommendation (Claude, 12 Nov, updated 22:15)
- **Reading his chats (the real ask):** TimelinesAI 10-day trial, linked to the number his business chats actually live on (German +49). Risk accepted only by Austin: if Meta flags it, that number is affected. Safer variant: link only a spare number added to team groups (sees groups, not his 1:1s).
- **Composio official WhatsApp:** keep, finish later for customer sending (add a number, business verification). Not useful for reading.
- **Long term:** unchanged (Desk Team room only if the bridge shows we still need it).

## Pending · Austin
- Pick: TimelinesAI on his main number (sees everything) vs spare number (groups only) vs wait. No default action: linking a number is his call (ban risk on his own number).

## Next step
1. On his pick: Austin starts the TimelinesAI trial and scans the QR; Claude connects TimelinesAI in Composio, tests list chats + read one thread, then wires a webhook mirror into our DB (Lovable job, $0 AI run cost).
2. Finish Meta side later: business verification + register a dedicated number (not his personal or the 214 line) for customer sending.
