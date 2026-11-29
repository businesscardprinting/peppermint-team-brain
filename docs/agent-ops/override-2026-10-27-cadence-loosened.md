# Override 2026-10-27 (Austin, live in the Quote Closer chat): loosen the follow-up cadence cap

Fold into `standing-overrides.md` (top) and Closer card §2.10 on the next board run.

> "I don't think there's anything wrong with two emails within seven days. I think that's too strict, especially if we're offering a free sample pack. We need to loosen that back up."

## Rule (replaces "2 per 7 days" in Closer card §2.10 and the Ops Bus check)
1. Unprompted messages (follow-ups, check-ins) per quote: max **3 per 7 days** (was 2), still max 4 per quote ever, still at least 36 h apart.
2. The first quote, requotes/resends and answers to something the customer wrote are **never** unprompted and never count toward the caps.
3. A free sample kit offer is a good reason to write; don't hold it back for cadence.
4. Temperature still rules: busy/cool customers get a HOLD, cold ones get nothing (card §2.10 otherwise unchanged).

## Platform
OPS-BUS-CADENCE-1 sent to Lovable 27 Oct ~21:05 UTC (`umsg_01m5zkxkzyewyvbdnby93ydtbm`): new counting, cap 3/7 d, cadence-only blocks become `pending_approval`, numbers in `agent_settings.cadence`. Build only; Austin publishes. Until it's live, the Ops Bus still enforces 2/7 d: an agent whose ladder send is blocked only by that cap posts a Needs-you approval card instead of waiting days.

## Why
QR-2026-1554 Doug @ Pictura Fragrans (27 Oct): follow-up #2 (free sample kit) was blocked because the quote email plus #1 counted as two unprompted messages, so the ladder (#1 day 2, #2 day 5) could never run on time. Sent from info@ Gmail on Austin's instruction instead.
