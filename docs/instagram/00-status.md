# Instagram channel: status (updated 2026-10-15 by the weekly production run)

## Shipped
- Weekly report 2 (in Drive, the project was out of room): https://drive.google.com/file/d/1UhE0T-D_24X-rwkixmG4GodXhQbJT3Jq/view . Reach 337 (−32% week on week), link taps 0, profile visits halved. Reels carry all reach above ~60 and all shares; carousels still win saves (Four Presses 5.1%, Spec 01 3.3%, Archive 02 3.2%). Last week's "send this to…" slide test failed (0 shares on the 3 carousels live so far).
- Report 1: `claude/instagram/reports/2026-10-08.md`.
- Week of 19–25 Oct produced and queued `ready`, all 13:00 UTC (9:00 ET), 7 posts per the ≥1/day override:
  - Mon 19 · Spec Sheet 03, Capra Bank (gold foil ibex on soft-touch, PMS 654 painted edge)
  - Tue 20 · From the Archive 04, die-cut shapes (razor, house key, triangle, notched)
  - Wed 21 · This vs That 03, foil + deboss vs spot UV on soft-touch (quoted builds; client not named)
  - Thu 22 · From the Archive 05, flat vs raised gloss (5 real jobs)
  - Fri 23 · Design Exploration 03, Cold Frame winter flower shop, Minneapolis (render, labeled not a client)
  - Sat 24 · Photo Reel "Rarity check" (16 s, common → legendary)
  - Sun 25 · Photo Reel "Guess the finish" (20 s, guess then reveal)
- Still queued from last week: Thu 15 Archive 03 and Fri 16 Design Exploration 02 (`ready`).

## Experiment running (report 2026-10-15)
- Two of seven posts are photo Reels cut in PIL + ffmpeg from real case-study and archive stills (no generative video, silent track). Read on 22 Oct: reach and shares per post vs the carousel average. If the Reels beat carousels on reach by 3× or more, This vs That and From the Archive move to photo Reels too.
- Production kit (PIL slide layouts + photo-Reel renderer) stayed local; no room in the project. Rebuild: slides #111111 with a 920 px photo band, Reels 1080×1920 with a 7% push-in and 6-frame crossfades. Fonts: Fontsource Instrument Serif, Inter, IBM Plex Mono (npm pack); mark from printpeppermint.com/favicon.svg.

## Off-queue posting
- The case-study side posts Reels straight to Instagram at ~15:30 UTC (4 this week; Jay Kos Sat 17, HOJA Wed 21, Fandom Thu 22 are scheduled). With our 13:00 slot that's 2 a day, the cap. They aren't in `queue.json`, so the publisher can't see them; the runbook's "one publisher" rule is no longer true in practice.

## Campaigns (video chat, 8 Oct)
- Rule in standing overrides (2026-10-08): ≥1 feed post every day incl. weekends; new campaign content waits `awaiting_go`; default if silent = hold. Weekends are now filled with established series (photo Reels) so the floor holds without a go.
- Still `awaiting_go`, all past their slots: Field Guide 01 (translation guide), Paper Cast "The regulars", Viral Five Made Slowly, The Thunk (Thu 15 22:00Z), Nour Rates Ep. 1 (Fri 16 22:00Z).

## Pending (Austin)
- Profile name and bio (playbook §8): still founder-named; link taps hit 0 this week.
- In-app: Meta AI label on VPP Ch. 1–3; "%23" captions on the 4 Oct Reels.
- Go/no-go on the awaiting_go items above.
- Real phone footage (30 min, hands only) for Process Reels.

## Next
- Thu 22 Oct weekly run: report 3 (photo Reels vs carousels), produce 26 Oct – 1 Nov (time moves to 14:00 UTC after 25 Oct per the task; check against 9:00 ET, which stays 13:00 UTC until US DST ends 1 Nov).
- Ask the case-study chat to add its IG Reels to `queue.json` as `published` or `ready` items so the daily cap and the report see them.
