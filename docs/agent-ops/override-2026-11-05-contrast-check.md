# Override 2026-11-05: catch low-contrast colour combinations before press (Austin, Cowork, on PP-2026-0860)

Austin, 5 Nov 2026: "It's the color combination that led to poor contrast or poor visibility... These are things we should also be checking and being proactive against... let them know so that they can change the color (or we can change it on their behalf...)." / Later the same day: "Running some basic contrast scans and at least giving warnings when they make a proof or print-ready files, just so somebody, either the customer, one of our human designers, or our vendor, sees that and maybe reacts to it... Please be smart and appropriate about these contrast rules. I don't want it to be so super-duper anal that it becomes annoying... not impeding the progress of an order."

Board run: fold a pointer into `standing-overrides.md` and the Pressman / Review Desk checklists.

## The rule (warnings, not gates)
1. **Who runs it:** the prepress/proofing agents (Orders Autopilot, Plate Room, Pressman pass) and the vector engine, every time they make a proof or print-ready plates. Humans (Aurora, Tom, Bailey) glance at the flag on the Review Desk; nothing waits on them.
2. **What it checks:** text and key marks against what sits behind them, judged as printed: soft-touch and matte lam deepen dark inks, uncoated and dyed stocks dull ink. Foil, emboss, deboss and blind layers are skipped (their own physics).
3. **One threshold, set low on purpose.** Flag only when an element is genuinely hard to read: about **2:1 or less** after the finish adjustment (PP-0860 v2 was 1.3:1). Everything above that passes silently. No amber tier, no nitpicks about tasteful low-contrast design.
4. **What a flag does:** a `🌗 Contrast:` line in the Pressman report and on the Review Desk card, plus **one plain sentence in the proof message** ("Your name prints very faint on this dark card; we can lift it a shade, set it in cream, or put it in the foil. Want that?"). Where the fix is obvious and small, the agent may include a lifted variant beside "as you sent it". It never blocks a send, never holds an order, never forces a variant.
5. **Faint on purpose is fine.** If the customer says keep it subtle, note it and move on.
6. **Vendor sees it too:** a flagged element is listed in the production key ("name intentionally low contrast, customer confirmed" or "flagged, customer chose v03").
7. **Fault link:** a near-invisible element we never flagged is our miss (free reprint under `override-2026-11-05-reprint-fault-and-whoops.md`). One we flagged and the customer kept is theirs.
8. **Admin build:** CONTRAST-CHECK-1 (part B of `claude/quality/lovable-prompt-REPRINT-FAULT-1.md`), amended 5 Nov to warning-only (see the send log).
