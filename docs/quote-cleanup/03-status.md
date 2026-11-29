# Quote Inbox Cleanup: status

**STILL PAUSED (updated Tue 13 Oct, ~15:10 New York).** Paused since Wed 7 Oct ~15:15. The 7-day window reached 31 Gmail sends with 4 hard bounces (12.9%), which tripped the §6 3% test. All 4 were dead or mistyped addresses on old data (5.4.1 ×2, 5.2.1, 5.1.1). There were no 5.7.x blocks, no spam complaints and no Gmail limit errors. Austin's Ask `acd27985` is still unanswered after 6 days. The kill switch in `01-playbook.md` still reads `STATUS: PAUSED`, so today's runs synced only and sent nothing.

## What Austin needs to decide (Ask acd27985)
- **My pick (unchanged):** for the 3% test, count only bounces that point at us (5.7.x, spam, sending limits). Track dead-address bounces separately, and pause only if they pass 10% of the 7-day window. The optional ~$2–4 mailbox check is a new vendor, so it's your call.
- **Why it's safe to resume:** the 9 Oct suppression backfill already pulled 33 known bounces and unsubscribes out of the queue. Today none of the 391 still pending are suppressed. The rolling 7-day window is down to 14 sends with 1 dead-address bounce, and after Wed it empties completely, so the original trip no longer applies on any reading of §6.
- **To resume:** flip the kill switch to `ACTIVE` and write the rule into §6, or just answer the Ask and the next run does both.
- **What's waiting:** 20 quote-thread backups, all overdue: the Mon 5 Oct batch (Brent Aldon QR-2026-0030, Scott QR-2026-0041, Dominica QR-2026-0063, Anthony Hernandez Rico QR-2026-0071), the Tue 6 Oct batch and the Wed 7 Oct batch. Angelina (QR-2026-0227) is the one `gmail_sent` contact without a backup, because her quote is archived. At 8 sends a run, clearing them takes about 3 runs before any new Gmail first touches.
- **Fri 16 Oct:** the 5 Oct batch reaches §5's 11-day line. I won't silence-close anyone whose backup was blocked only by the pause. If the pause runs much longer, though, the backup's "in case it got buried" line will point at a 2-week-old email, and it may be kinder to send a fresh short note than a backup.

## Today (Tue 13 Oct)
- **Sends:** 0 (paused).
- **New customer replies:** none.
  - A Gmail search (spam and trash included) found no mail since Mon from any address we've emailed, and no inbound mail mentioning any of our QR numbers.
  - No customer messages on any cleanup quote thread in the last 30 hours.
- **New bounces:** none for cleanup addresses. Today's one bounce (daniel@dawsonpremierlawns.com, 5.1.1) came from another agent's send. It's not in the tracker.
- **Orders, closes, status changes:** none among the 25 contacts we've touched. A bulk update touched ~1,400 quotes at 06:37 UTC today (another job); their status and archive flags didn't change.
- **Correction to Monday's note:** two pending contacts had in fact ordered since the snapshot. I caught it today and moved both to `skipped` so they never get a "still interested?" email:
  - Andy Z (QR-2026-0362) ordered PP-2026-0794 on 8 Oct.
  - Pablo Galimany (QR-2026-0540) ordered PP-2026-0799 on 9 Oct.
  - Their quotes are still open. If those orders cover the same project, they can be closed as superseded during the next tidy-up.
- **Silence closes:** none due (see Fri 16 Oct above).

## Replies so far (running total)
- **Yes, 2:**
  - Andrew Biller @ WaveCore (QR-2026-0129) ordered PP-2026-0766.
  - Ivan Freaner (QR-2026-0223) engaged. Austin is handling him; he referred us to Angelina at Saint Boniface.
- **Later:** 0.
- **Close, 3:**
  - Seo Jun Oh @ ICR-ICC (QR-2026-0126), project delayed.
  - Clay Robbins (QR-2026-0306), ditched the idea.
  - Judie Burney (QR-2026-0213), contact left. Her quote is reopened and is now Austin's thread with Melanie Chin (held).
- **Closed silent:** 0.
- **Still waiting on a reply:** Angelina @ Saint Boniface (QR-2026-0227), emailed Wed 7 Oct on Ivan's referral.

## Bounces and safety
- 4 hard bounces in total, all dead addresses, none since Wed 7 Oct. Carrie K Kelley (QR-2026-0172) is also in `bounced`, but she was suppressed for an old unsubscribe, not a bounce.
- **Jenifer @ Trident Strategic Partners (QR-2026-0236)** bounced on 7 Oct. Her quote is deliberately left open because Trident moved domains. The mobile number on her quote would reach her.
- **7-day window (rolling):** 14 sends, 1 dead-address bounce, 0 spam complaints, 0 limit errors.

## Counts (end of day)
pending 391 · gmail_sent 21 · yes 2 · no 2 · bounced 5 · held 11 (10 D + Judie/Melanie) · skipped 37.

## D list (held, never messaged; for Austin)
Joseph Williams QR-2026-0042 · Maggie QR-2026-0076 · Cathy QR-2026-0079 · William Darling QR-2026-0085 · Noor QR-2026-0097 · Kayla Eldridge QR-2026-0099 ($512.50) · Tara Parker QR-2026-0105 ($390) · Hoontae Jung QR-2026-0119 ($240) · Sophia Ryan QR-2026-0127 · Kayli House @ Oil and Cotton QR-2026-0148. Also held, but Austin's own thread: Judie/Melanie QR-2026-0213.

## Next
- **While paused:** runs sync replies only.
- **On Austin's go:**
  - First, the 20 overdue backups, oldest batch first, within the 8-a-run cap. Before Dominica's (QR-2026-0063), check whether pricing has already gone to her, and hand off instead of sending if it has.
  - Then about 12 Gmail first touches a day, oldest pending first.
