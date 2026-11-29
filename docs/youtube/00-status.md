# YouTube channel fix + long-form series: status

Owner: this lane (YouTube). Other chats: don't retry YouTube uploads or start a parallel fix; hand off here.
Plan doc (Austin-facing): https://claude.ai/artifact/K99f3doQpHnnhqmMUtKsip ("YouTube: Fix + Long-Form Evergreen Plan").
Direction rules: `claude/agent-ops/override-2026-10-24-youtube-longform.md`.

## 24 Oct 2026 (Cowork, Austin chat): diagnosis
- **Wrong channel.** Composio YouTube account `youtube_bier-oflete` is channel `UCiDyKZxVAx5QnKSr03tHFCw` (@printpeppermint1453: 0 subs, 11 views, 2014 Zendesk screen recordings). The real channel is `UCqxBCD0mtLH5CjIlonwStlw` (@printpeppermint, "Print Peppermint - Luxury Print Products", 1,820 subs, 256 videos, ~455k views). Austin confirmed 24 Oct that @printpeppermint is the right one.
- **Every API upload there is now "Deleted video"**: YeeKtGm6dUA, Hk0pfqVKL2k, vb8erDSeDmg, TZIMZXtELDU (4 Oct), Xk3YdSfMV74 + zBn7qjELFns (what-if-4, 12 Oct; board wrongly said "scheduled for 27 Oct"). A Predis.ai upload (jtG8kSpEILY, Apr 2026, own app) survived on the same channel, so the cause is Composio's upload path/app, not our files. Exact failureReason unknown.
- **Shared quota.** Since 1 Jun 2026 videos.insert has its own bucket: 100/day per Google Cloud project. Composio's managed app is one Google project shared by all Composio customers worldwide (not our team). Postiz reports the same bucket exhausted daily since 16 Oct.
- **Not a Google vs Anthropic block.**
- **Long-form gate:** real channel `longUploadsStatus` = unspecified → verify at youtube.com/verify before any >15 min upload.

## Decisions (Austin, 24 Oct)
- Keep Composio; Austin will create our own Google Cloud project + OAuth client and plug it into Composio (not tonight; remind him).
- Long-form evergreen explainers first; don't remake the two winners (RGB/CMYK/PMS, gold foil comparison); polish them.
- Visual method: real samples photographed, then styled with AI.
- Goal: revenue and profit via views, subscribers, site links; sponsorships later.

## Done 24 Oct
- publish_queue: 22 unposted YouTube rows held (`hold_until = 2026-11-30`, YT-FIX-1 note). Backup `publish_queue_youtube_backup_20261024`. Rollback: restore `hold_until`/`error_detail` from the backup by id.
- Needs you: ops_tasks `1804676a`, due Tue 27 Oct 08:00 UTC; default = stay on hold + manual Studio upload pack.
- Reminder: chat nudge `trig_01WmsSgU9GFD2Z8iz5CNeeKe` fires Sun 25 Oct 09:00 UTC (10:00 Berlin) in Austin's chat. An iPhone Reminders entry was also attempted; the app didn't answer, so it may or may not exist.
- Plan doc v2: series "Print, Explained" (working name); episode 1 = Every Printing Method Explained; 12-episode slate; growth + money ladder + sponsor shortlist; budget cap $68/long episode + $8/Short (~$360–400/month at 1/week).

## Fix steps (Austin, ~20 min)
1. youtube.com/verify on the real channel.
2. Google Cloud project `peppermint-youtube` → enable YouTube Data API v3 → OAuth consent External, scopes youtube.upload + youtube → Publish app.
3. OAuth client ID (Web) with Composio's redirect URL.
4. Composio Auth Configs → YouTube → own credentials → reconnect → pick "Print Peppermint - Luxury Print Products".

## Next (agents)
1. After Austin's steps: confirm connection = `UCqxBCD0mtLH5CjIlonwStlw`; remove `youtube_bier-oflete`.
2. One private test Short with containsSyntheticMedia set; still `processed` after 1 h? If not: read failureReason; fall back to direct upload from our own server on the same Google project.
3. Release the backlog one film a day, oldest first. what-if-4 needs a fresh upload.
4. Polish the two winning videos (chapters, pinned comment, description links to current pages, end screens, playlists). Titles/thumbnails unchanged without Austin's OK. Also refresh the channel About text (2014 URLs).
5. Episode 1 (printing methods) in its own chat per `claude/video/KICKOFF.md`; Austin shoots/supplies real sample photos.
6. After episode 1 is live: Lovable job to embed episodes on product pages with VideoObject markup.
