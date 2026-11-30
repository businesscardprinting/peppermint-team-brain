# Inventory: what can't be copied into the team account

Written 25 Nov 2026 from Austin's personal account (kickoff step 1.7). Connectors, scheduled agents and shared pages don't move by copy. This is the list, and who gets what.

## Connectors

Connected in Austin's account today (25): Adspirer (Google/Meta ads), Ahrefs, Buffer, Canva, Claude Docs, Cloudflare, Composio (Gmail, Calendar, GitHub and more via one login), DataForSEO, ElevenLabs, Firecrawl, Gmail, Google Calendar, Google Drive, Higgsfield, Kive, Lovable (builds and database), Lovable Peppermint (customer account tools), PayPal, Recraft, Stripe, Supabase, TikTok for Business, Upwork, Wispr Flow, Claude Code remote (scheduled tasks).

Team account policy (kickoff Part 2.6):

| Connector | Staff | Austin |
| --- | --- | --- |
| **Peppermint Staff connector** (custom, `staff-mcp`) | Yes: the main way their Claude touches quotes, orders, vendors; each person signs in with their admin login; per-person switches in /admin/team/capabilities | Yes |
| GitHub, `peppermint-team-brain` only | Read | Full (plus the private brain repo, on his seat only) |
| Google Drive (Peppermint shared folders) | Read + write, no deleting (give staff the Contributor role on the shared drive) | Full |
| Google Calendar (info@) | Everyone: read + make changes | Full |
| Gmail info@ | Read any time; send only as the logged fallback when the admin send fails or a guardrail wrongly blocks an important message (`docs/agent-ops/override-2026-11-29-staff-gmail-fallback.md`) | Full, sends gated |
| Firecrawl | Yes, inside their cap | Yes |
| Recraft, Higgsfield | Everyone, Francis included (he fixes files when designers are offline), with a monthly credit cap set inside those apps; max 2 renders per quote without Austin | Yes |
| Lovable (builds and database) | No | Yes |
| Stripe, PayPal, Upwork, Adspirer, Cloudflare, Supabase, Composio, Buffer, ElevenLabs, Canva, Ahrefs, DataForSEO, Kive, TikTok, Wispr Flow, Lovable Peppermint | No | Yes |

Notes:
- **Composio** holds Gmail, Calendar and GitHub logins for the scheduled agents. Don't add it to the team org: one Composio login gives access to every account connected behind it.
- **Kive, TikTok, Wispr Flow, Lovable Peppermint** weren't in the kickoff table; default is Austin only.

**Under discussion (Austin, 30 Nov):** direct Lovable, Supabase, Stripe (read-only or coupons), Cloudflare, Composio for staff. Recommendation: staff reach quotes, orders, payment status, messages and coupon codes through the Peppermint Staff connector instead, so every action is logged under their name and the guardrails run.

## Scheduled agents

All scheduled agents keep running in Austin's personal account until the January cutover (kickoff decision 5). **Never run the same agent in both accounts.** Nothing is scheduled on staff seats.

Team-facing agents the team will notice (they keep running from Austin's account):

| Agent | Schedule | Model | What it touches |
| --- | --- | --- | --- |
| Team Desks: morning lists | Weekdays 04:20 UTC | Opus | Builds each person's list on the admin Today board and their Claude "Today" page |
| Quote Autopilot | Every 2 h (as of 14 Oct) | Opus | Sends first quotes |
| Quote Closer A / B | :09 and :39, US customer hours | Opus | Follow-ups and customer replies on quoted leads |
| Orders Autopilot, Plate Room | Every 3 h (as of 14 Oct) | Opus | Orders through proofing and print files |
| Order-specific watchers (e.g. IRIS PP-2026-1097 customs) | Every 3 h, end dated | Haiku | One order's inbox and tracking |

The full list with costs is kept on Austin's side (private repo). It is not complete yet: see the status note.

## Shared pages (Claude artifacts)

| Page | Who uses it | Needs sharing into the team account? |
| --- | --- | --- |
| Each person's "Today" page (Bailey ×2, Francis ×2, Aurora, Tom) | That person | No: they open by link; ticks happen on the admin board |
| Team recap page, Black Card training quiz, Closer Field Guide | Whole team | Yes: export or re-share once the Team Desk project exists (links to collect from Austin) |
| Incentive program draft, team plan | Austin only | No |
