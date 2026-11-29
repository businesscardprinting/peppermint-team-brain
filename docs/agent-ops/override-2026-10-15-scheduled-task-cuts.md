# Override 2026-10-15 · Scheduled tasks cut to the bone; code first, Claude only for judgment

**Source:** Austin, Cowork AI-spend chat, 15 Oct 2026. This override wins over older task prompts, playbooks and the cadence lines in the 14 Oct overrides.

> "As much as possible built as code… either write as a timed cron job in lovable code or use some of these other less expensive decision coordinator models like Jev and Clef… anything you think we can really accomplish successfully, even if it's a simplified version, I'd much rather not be burning cash unnecessarily every day."

## Standing rules
1. **Code before Claude.** Any repeating job that is mechanical (copy a queue to a platform, sync rows, ping a feed) is built as a Lovable edge function + pg_cron, not a Claude scheduled task. Claude runs only where judgment or writing is needed.
2. **Posting is posting.** Social tasks publish scheduled content only: no listening, no monitoring, no comment or DM replies (extends `override-2026-10-14-no-listeners-publish-only.md`; the Empath "OFF" keyword exception is retired). New content goes onto a schedule once, through a one-off agent or the content queue, and gets posted without a recurring Claude task once CODE-JOBS-1 is live.
3. **Cadence caps (UTC).** Austin runs any task by hand when he needs it sooner.

| Task | Runs |
|---|---|
| Orders Autopilot | 4×/day at 06:54, 11:54, 16:54, 21:54 |
| Quote Autopilot | 4×/day at 07:24, 12:24, 17:24, 22:24 |
| Plate Room | 4×/day at 06:56, 11:56, 16:56, 21:56 |
| Quote Closer | 2×/day at 13:09, 21:09; reads only `claude/quote-closer/closer-card.md` on full runs |
| Taskmaster | 2×/day at 01:17, 09:17 (morning lists for everyone; middays for Austin and Aurora only) |
[line removed: personal]
| Empath poster | 2×/day (13:05, 19:05 Berlin) until 24 Oct, post-only |
| Pinterest poster | 1×/day (13:07) until CODE-JOBS-1 takes over |
| Google Ads | Mondays 08:46 Berlin |
| Command-center board | Mondays 07:36 Berlin (folds the inbox) |
| Housekeeper | daily 02:46 |
| Brain sync | daily |

4. **Switched off 15 Oct:**
   - Bank Desk
   - Quote inbox cleanup
   - Conversations sync (SQL part now pg_cron job 1646)
   - Bailey loop
   - Empath monitor
   - Party tracker
   - Consultation prep briefs
   - Rule Smith
   - Eventbrite follow-up
   - Contractor pay pre-review
   - Pinterest weekly read
   - Instagram publisher (nothing queued; posts are scheduled natively in Meta)

   Rollback for any of them: `update_trigger enabled=true`.
6. **Quiet window for risky changes (Austin, 15 Oct ~13:00 UTC):**

   > "We don't want to fuck with the database while my employees are working or my clients are browsing. I think that is a good rule. Even if I, as the founder, get excited… and I get eager and I get impatient, that's probably not a bad rule to keep… it's fine if there's a little delay."

   - Lovable publishes, schema migrations, bulk DB writes and heavy jobs go out on a timer in the morning window (sends from ~06:00 UTC, landed before 12:00 UTC, while US customers sleep). Never ad hoc during staff hours or peak browsing, even when Austin asks for it "now".
   - The only exception is a live customer dead end (lockout, broken checkout, broken order page). That is fixed the same hour.
   - Publishing itself stays Austin's click unless he hands it over in writing.
7. **No new recurring Claude task** without the `claude/policies/ai-cost-discipline.md` statement to Austin (what, how often, model, $/day and $/month).
