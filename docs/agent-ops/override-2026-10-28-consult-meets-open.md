# Override 2026-10-28 (Austin, Cowork): consultation Meets are open; whoever leads the call never waits on a host

Austin: "Do I have to manually set the co-host permissions for each appointment? ... can we globally just have the meeting be open, like we do on Whereby for my other project?"

Board run: fold into the top of `standing-overrides.md`.

## Rule
1. Every customer consultation Meet created by our booking system is **Access: Open** (anyone with the link joins, no knocking, no host needed). Per-meeting co-host setup by hand is retired. Build: `claude/consultations/lovable-prompt-MEET-OPEN-1.md`.
2. Meetings stay organized by info@ (policy `claude/policies/customer-calls-hosted-by-info.md` unchanged), so Gemini notes and transcripts still land in info@ Drive.
3. Until MEET-OPEN-1 is live: if a customer is knocking and nobody internal is in the call, the lead calls the customer's phone within 3 minutes and runs the consult by phone (Taskmaster 15 Oct rule), then tells Austin.
4. Whereby vs Meet and the phone system are open questions, not decided (see `claude/consultations/00-status.md`). Don't move calls to another tool without Austin.
