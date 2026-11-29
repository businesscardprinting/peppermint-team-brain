# Video kickoff: start every new video in a NEW chat

Austin, paste this into a fresh chat (or just say "new video, see claude/video/KICKOFF.md") and fill in what you know. Blanks are fine: Claude picks sensible defaults and says which.

```
NEW VIDEO
Subject / card / client:            (real job? photos or files attached? or an invented/homage piece?)
Real client or design exploration:
The one idea (one sentence):
Lens / director / DOP vibe:         (or "pick one" → Claude proposes 3 from lens-rotation.md)
Reference stills:                   (zip / links; Claude studies these BEFORE generating)
Music mood:                         (or "pick")
Voice-over:                         (none / narrator / founder voice)
Length + formats:                   (default: 16:9 ~40 s first, 9:16 after approval)
Case study page:                    (default: yes, built with the socials)
Socials:                            (default: IG, FB, Pinterest, TikTok, YouTube; tag the maker/subject)
Deadline / posting date:
Budget ceiling:                     (default: ≤ $25 generation spend before showing v1)
```

## What Claude does at the start of every video chat (no need to ask)
1. Loads the `peppermint-video-production` skill and reads:
   - `claude/agent-ops/standing-overrides.md` plus the video overrides listed in the skill (§0);
   - this file;
   - the last two finished rounds' `00-status.md` for the current house patterns.
2. Checks there's no other chat on the same film (ACTIVE-BOARD / inbox), then creates `claude/case-studies/<slug>/00-status.md` with the brief above, and the Mac folder `Pressroom samples/round-NN-<slug>/`.
3. Checks Higgsfield and ElevenLabs balances and states the planned spend.
4. Sends v1 (16:9) for notes. Nothing is posted until Austin approves.
5. On approval:
   - builds the case study page (rehost to our storage first) and the 9:16 hook-first cut together;
   - schedules socials in a free slot (checks `publish_queue` for clashes);
   - logs every Lovable send in the day's send log.
6. Closes the chat by updating the round's `00-status.md` (shipped / pending / next).

## One chat per video
Long chats get compressed and lose rules and details (this caused the 22–24 Oct "made with AI" and deleted-post slips). Start a new chat per video, or per round of notes if it runs long. Everything worth keeping lives in the round's `00-status.md`, so a new chat can pick it up.
