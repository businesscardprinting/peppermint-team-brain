# Override 2026-11-01 · Social bots stay on, one post per channel per day (Pinterest 2/day); win-back re-dated

**Source:** Austin, Cowork chat, 1 Nov 2026 (verbatim): "yes please dont stop any of our social posting bots and one per day is good for now" · "yes schedule the win back email for tuesday" · "tell me where and how to get youtube connected and anything else that is needed and disconnected" · later the same night: "ok pinterest reconnected now, please make sure those are posting each day at an appropriate volume as well please". This beats the 15 Oct cadence table (`override-2026-10-15-scheduled-task-cuts.md`) for social posting.

## Rules
1. **No social posting bot gets switched off** for cost or tidiness without Austin's say-so. Pause only on a real fault (wrong account, banned word, platform error), and say so on the board.
2. **Cadence per channel per day:** **Pinterest 2 pins/day (Austin 1 Nov: "appropriate volume")**, posted in the one 13:07 UTC run a few minutes apart, different product families where possible. Instagram queue 1/day, YouTube 1 upload/day (Short + 16:9 of the same series count as one), TikTok via Buffer as scheduled. Instagram total stays ≤ 2/day including off-queue Reels from other chats.
3. **YouTube stays on hold** (YT-FIX-1) for the Composio route. Buffer is now connected to the real channel @printpeppermint (`UCqxBCD0mtLH5CjIlonwStlw`, 1 Nov); no bot uploads to `youtube_bier-oflete` (orphan @printpeppermint1453). Owner: `claude/youtube/00-status.md`.

## Applied 1 Nov (~21:52 UTC, 31 Oct)
- Social poster `trig_01Y7DK2aqmBx2k73hzae6iZ8` (13:07 UTC, Sonnet): prompt now 1 per channel per day; skips YouTube until the hold is lifted. Rollback: restore the 15 Oct prompt (8 pins/run) from the brain repo.
- Instagram publisher `trig_015uBJTnKu9arT9ggWSUtqKu` re-enabled, `3 14 * * *` (14:03 UTC = 9:03 ET), one queue post/run, Sonnet. Cost ~$0.15–0.40/run ≈ $1–3/week (Austin approved). Rollback: enabled=false. Needs-you card `c00eb396` closed.
- Win-back **f1-b** (lapsed 1–2 yrs, 157 recipients, 160 eligible after open-work suppression): `overdue_hold` → `scheduled` **Wed 4 Nov 10:00 recipient-local**, not Tue 3 Nov: 3 Nov is US Election Day and on the email calendar's never-send list. One word from Austin ("Tuesday anyway") flips it. Also fixed a broken button label. Overdue card `45c775c3` closed.

## Applied 1 Nov (~22:40 UTC, 31 Oct): Pinterest volume
- Social poster prompt updated again: Pinterest cap 2/day (gate counts posts per channel per UTC day), "must post when the gate returns due rows", numeric board-id guard, low-queue warning (< 10 left). Same single daily run, so extra cost is one more pin call (negligible). Rollback: set the Pinterest cap back to 1 in the prompt.
[line removed: personal]

## Still open (Austin)
- The 3 held wedding-exploration pins (f71ad952, a833a5c1, 09f55a5a): post or not?
- Composio Stripe `stripe_woom-staboy` ("print-peppermint") stuck in *initializing*; `stripe_cise-lice` (acct_1KvbhsCaJKTmQmTU, "Peppermint", info@) is active.
