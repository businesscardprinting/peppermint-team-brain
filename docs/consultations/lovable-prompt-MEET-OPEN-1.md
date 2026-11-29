# MEET-OPEN-1 · Consultation Meets open to anyone with the link, auto transcript + notes (Lovable, BUILD only, no publish)

Written 28 Oct 2026 04:20 UTC (Cowork, Austin chat on Bailey's 27 Oct calls). **SENT 28 Oct ~10:28 UTC**, `umsg_01m610rsttea3anb06mtvcxf77` (Austin chat: "have all the Google Meet appointments be wide open… still want transcription on automatically"). Logged in `claude/command-center/lovable-send-log-2026-10-28.md`. The sent text added: moderation OFF, auto transcription + Gemini smart notes ON (recording unchanged), backfill runs right after build (same-day first), fix Taylor Frazier's 27 Oct row, keep `default_guests` and info@ as organiser.

## Why
27 Oct: Taylor Frazier @ Laurent Ranch sat in the Meet waiting room and emailed info@ ("waiting for someone to let me in"). Bailey (outside Gmail guest) can't see or admit knocks; Austin had to join as info@ to admit her. The 20:30 call (Emil @ Emerson Studio) then never connected.
Cause: Calendar-created Meets default to **Trusted** access. `book-consultation` never sets Meet access (no Meet REST call as of commit fb413844). BOOK-BAILEY-1 step 3 never shipped.

## Verify first and report
1. How `book-consultation` authenticates to Google and whether info@ can call Meet REST API v2 with `meetings.space.settings` (or `meetings.space.created`). If not, stop and report the exact step for Austin.
2. Where the Meet code comes from after create (`conferenceData.conferenceId` / `hangoutLink` → `consultations.meeting_link`).

## Build
1. After every create/reschedule of a `google_meet` consultation: `GET spaces/{meetingCode}`, then PATCH `config.accessType=OPEN`, `config.entryPointAccess=ALL`, `config.moderation=OFF` (if accepted), `config.artifactConfig.transcriptionConfig.autoTranscriptionGenerationType=ON`, `config.artifactConfig.smartNotesConfig.autoSmartNotesGenerationType=ON`. Recording unchanged. If artifact fields are refused, still set OPEN and report why.
2. Never fail a booking over a Meet error: `calendar_sync_error='meet_access:<msg>'` + one `operational_alerts` row.
3. Backfill right after build: upcoming `google_meet` consults (confirmed/rescheduled, next 30 days), same-day first. No customer calendar emails. Report per row.
4. Admin consult page line: "Access: Open · anyone with the link joins · transcript on" (or the error).
5. `possible_no_show` bug: report what the check uses; count a Gemini doc in info@ Drive or a staff page-view during the slot as held; fix Taylor Frazier's 27 Oct row (4117a12a…).

## Acceptance
Signed-out browser joins with no knock and no host; reschedule keeps Open; forced API error still books and logs; transcript/notes config read back; backfill count reported; `bun run build` exits 0.

## Don't touch
Pricing, i18n, studio-next, `studio_brain`, customer email copy, `default_guests`, organiser info@. Additive migrations only (06–12 UTC or park `.lovable/pending/meet-open-1.sql`).

## Rollback
Remove the patch call; PATCH existing spaces back to `accessType: TRUSTED`.
