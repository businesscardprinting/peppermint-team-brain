---
name: inbox-ticket-integrity
description: Austin's push to make sure every customer email to info@ reaches the support-ticket system and gets acted on, plus clean email deliverability; read when the inbox agent, Gmail forwarding, support tickets or email subdomains come up
sources: [cowork]
aliases: [inbox agent, support ticket inbox, Gmail forwarding, email deliverability]
---
- [stated] Main inbox is info@printpeppermint.com (Gmail); all mail is forwarded into the site's support-ticket system, which works as the team's inbox
- [stated] Long-standing worry: not every important email made it from Gmail into the ticket system, so some customers got ignored; wants a check that guarantees every client/lead email becomes a ticket
- [stated] Wants agents watching the ticket inbox: new orders, reorders and quotes become quote_requests for the Quote Autopilot; problems get a reply asking for photos/video or a call with Austin to plan a reprint; the goal is customers never waiting and feeling like the top priority
- [stated] Open to a more modern email service if it improves efficiency, organisation or accuracy
- [stated] Wants transactional and marketing email kept on separate subdomains so bulk sends don't hurt the transactional reputation
- [stated] Prefers recurring automation as native code/cron in the Lovable/TanStack app over scheduled Claude tasks, since Anthropic token spend costs money
- [stated] Wants ticket emails shown as they look in Gmail; dislikes the stripped, low-contrast rendering in dark mode
- [stated] Wants to cancel Zendesk (paid monthly; not urgent) after moving its ticket archive somewhere fast and queryable (Google Drive or a server)
- [stated] Vendor emails (e.g. our RFQs to manufacturers in China) must never become quote requests; they belong in Support / the vendor communication area, kept separate from client quotes
- [stated] printpeppermint.com has a catch-all: mail to any address at the domain (e.g. vendor@, customer@) lands in info@
- [stated] (Oct 2026) Wants a personal austin@printpeppermint.com inbox for financials, Upwork and other things staff shouldn't see; meanwhile such mail can go to his personal Gmail (austinterrill@gmail.com). Wants the info@ inbox cleaned of marketing junk so important personal and business mail surfaces; Francis has no Gmail access and needs another way to follow vendor email threads
- [stated] (Oct 30 2026) Email block list must be manual-only: no address gets added unless Austin requests it; open customer communication matters more than clean data. Wants a warning so someone texts or calls a customer who isn't getting our emails on a time-sensitive project
- [stated] (Nov 2026) Wants agents also watching the Gmail inbox directly as a backup, so an email that never reaches the ticket system still becomes a quote/reorder request; wants human workflows (Bailey, Francis, himself) as backup to the AI, not the other way round; leads must never again sit unanswered; willing to pay for a smarter model on lead detection
- [stated] (17 Nov 2026) Mail to the old Zendesk inbox must get the same filtering and quote/order detection as info@ support tickets; when customer language detection misbehaves, default to English
