# Override 2026-11-18 (Austin, Cowork): every Google Meet is created on info@ with recording and transcript on, going forward only

> "All the Google Meets need to be set on my info@printpeppermint.com Gmail account, please, not on the Austin Terrell at Gmail." / "Anytime I prompt you to make them, I don't mean all the ones that are currently scheduled. Don't fuck with those." / "Any of them that I privately said, 'Hey, the one for Aurora and me, the one for Tom and me,' that's what they always need to be attached to my info@printpeppermint to make sure there's recording, and to make sure that the transcript goes on my drive and all that good stuff."

Applies to every chat, agent and scheduled task. Canonical policy: `claude/policies/customer-calls-hosted-by-info.md`, updated today.

1. **Any Meet Austin asks an agent to set up goes on info@printpeppermint.com.** This includes 1:1s and check-ins with his team (Aurora, Tom, Bailey, Francis), vendor calls and customer calls. Create it with Composio `googlecalendar` (`googlecalendar_tuba-unsash`, alias info-printpeppermint).
2. **Right after creating it, set up the Meet space with Composio `googlemeet` (`googlemeet_subaid-utter`):**
   - access Open;
   - auto recording ON;
   - auto transcription ON;
   - Gemini smart notes ON.
   That way the recording, transcript and notes land in info@'s Drive. If a setting is refused, the booking still stands. Say which setting failed in one line.
3. **Never create Meets with `mcp__Google_Calendar__*`.** That connector is austinterrill@gmail.com, which puts Austin in the waiting room on his own call, and the transcripts miss info@'s Drive. Use it only to read his free/busy.
4. **Don't touch meetings that are already scheduled.** Don't move, recreate or re-host them unless Austin names that meeting.
5. Trigger: "Austin / Tom: check-in", 18 Nov 12:30 Berlin. It was made 17 Nov on the personal calendar (event `o43ghujjooipd3l0svrr8qfci4`) and stays as it is.
