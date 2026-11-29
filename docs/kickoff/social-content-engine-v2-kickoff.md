# Kickoff · Social Content Engine v2 (fresh thread, 2 Nov 2026)

Austin is starting a clean thread for the social / case-study video agent (the old one was drifting). Paste into a new chat: "Read claude/kickoff/social-content-engine-v2-kickoff.md and start."

## Orient first (rules 2, 3)
Read: `claude/command-center/ACTIVE-BOARD.md`, `claude/agent-ops/standing-overrides.md`, `claude/instagram/00-runbook.md`, `claude/instagram/reports/2026-10-29.md`, `claude/video/director-treatments/lens-rotation.md`, `claude/outreach/film-outreach/00-status.md`, `claude/youtube/00-status.md`. You own the content PLAN and the case-study/film production queue. The Instagram publisher stays the only IG poster; the Pinterest chat owns Pinterest posting; YouTube uploads stay held until the real channel is reconnected.

## Austin's ask (2 Nov, in his words, condensed)
1. Connect the agent to three sources: the local **Zendesk archive** (Austin's Mac), **Google Drive** (job folders, proofs, customer art), and **past orders** in the Lovable DB.
2. Build a **new content plan + schedule, prioritised by impact**: high-profile brands first, then the coolest projects design-wise and spec-wise.
3. **Balanced spread of product types** so we don't look like a business-card-only printer: stickers/labels, pocket folders, packaging/boxes, invitations, letterpress stationery, NFC/metal, menus/placemats, etc.
4. Instagram is doing well: lean on the video case studies + case-study pages formula.

## Sources and how to reach them
- **Zendesk archive:** `~/Downloads/Zendesk Archive/` on the Mac (222k tickets, 99k attachments, FTS5 DB). Query with `python3 ~/Downloads/"Zendesk Archive"/_work/zd.py who|search|ticket …` via device_bash, or `zendesk.db` read-only (`file:…?immutable=1`). The folder must be connected to the chat (only peppermint-brain is connected today; ask Austin to add it). Internal only: PII + vendor data never leave.
- **Drive:** Google Drive connector; find the job folder by ticket/order number, then `parentId = '<folder>'`. Pull the customer's real vector/print file before any film.
- **Orders:** Lovable project `29d6005c-819c-4a6e-8805-422ccd239572` (orders, order_items, quote_requests, case_studies, publish_queue). 150+ case studies already exist: check before proposing a duplicate.

## Ranking (score every candidate)
- Brand weight (recognisable company / person / designer, follower count) — highest.
- Craft wow (unusual spec: thick duplex, painted edges, sculpted emboss, die-cut, laser windows, NFC/metal, special papers).
- Product type gap (boost under-represented types; cap business cards at ~1 in 3 posts).
- Asset readiness (real art/proof/photos in Drive or Zendesk).
- Permission: real clients only if they can be shown; tag the subject per the 17 Oct override; homages labelled as unofficial.

## Deliverables (first session)
1. Ranked longlist (top ~40) with product type, brand, spec hook, assets found, source ticket/order.
2. A 6-week calendar (IG feed + Reels, case-study page per film, Pinterest pins handed to the Pinterest chat), balanced by product type, as a Sheets artifact.
3. Pick the first 3 films and open their 00-status.md files.

## Standing rules that apply
Firewall (no vendor names, costs, production location, freight, broker); rasters only, never source files; quiet AI disclosure (22 Oct); real art + true physics (22 Oct); director/DOP lens chosen for contrast (21 Oct); naturalistic look for real-client films (24 Oct); hooks lead with the person, number or problem, payoff in the first 3 s, max 5 hashtags (29 Oct IG report).

## Known gaps to flag, not fix here
- Pinterest metrics sync: `pinterest_pin_metrics` still has 0 rows on 2 Nov 11:41 UTC (after the 05:40 cron), so the feedback loop has no data. Pinterest chat owns the fix.
- YouTube: Composio is logged into the wrong channel; uploads held.

## Cost (rule 12)
One-off research in chat is fine. Any recurring scan, weekly planner or listener: state model, frequency, $/day and $/month to Austin before creating it. Mechanical ranking and scans belong in server-side SQL, not tokens.
