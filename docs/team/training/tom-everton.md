# Tom: Prepress Designer and Quality Coach

*Peppermint team training · 5 October 2026*

Tom, our AI now builds most proofs and print-ready vector files. Your main job is to be the expert eye that grades every one of them and fixes what isn't right. That's how the agents learn to build files the way a great prepress artist would.

## How Peppermint works now

Our AI agents now do most of the routine work end to end: quoting, follow-ups, proofs, print-ready files, vendor handoffs and order updates. They work through the same admin panel you use, and every message they send is marked "Agent".

Your job changes from doing every step by hand to **coaching the agents**. You check what they produce, grade it, and correct it when it's wrong. Your grades and corrections are how the agents learn our standards. A thumbs-down with a reason and the right answer ("price too high, should be about $395", "foil gap 0.12 mm inside the monogram, under the 0.15 mm floor: flag it, don't redraw") teaches more than anything else you can do.

This is not a plan to replace you. The agents handle volume; you bring the taste, judgment and care they don't have yet. The better you coach them, the less repetitive work lands on you.

**The Taskmaster.** An agent called the Taskmaster plans your day. At the start of your shift it emails you your tasks, in priority order. During the day it reminds you whenever something is getting close to its deadline, measured against our speed targets below. **Got a question or stuck?** Reply to any Taskmaster email. It answers from our rulebook, policies and order history, or passes it to Austin and tells you when he's answered. (WhatsApp alerts come next, once our business number is live.)

**Our speed targets.** These are the baselines we hold ourselves to:
- a new quote request gets a first reply within **30 minutes**;
- a paid order with usable artwork gets proof v1 within **30 minutes**;
- a change request gets proof v2 within **30 minutes**;
- a proof the customer hasn't approved gets a nudge at 12 hours, and at 24 hours a person reaches out directly (resend, email or text) so the job keeps moving;
- every AI proof or file gets a designer's grade within **24 hours**;
- a live chat waiting for a person gets an answer within minutes during your hours.

The agents carry most of this. The Taskmaster tells you when a human is needed to keep us on time.

**How to give feedback.** Wherever an agent produced something (a message, a price, a render, a proof, a file), you'll find a thumbs up/down. On a thumbs-down, pick a reason and, whenever you can, write what it should have been. On the Review Desk, use the checklist and the grade buttons. Only grades in your own area count as training data; anything else is still welcome as a comment.

## What changed 8 Oct: foil lines are much finer than we thought

Tom caught that our redraws were thickening and simplifying customers' marks to meet our old 0.6 mm foil rule (the Chad Montgomery wave was the clearest case). Austin asked our foil and letterpress partner, who answered: "The minimum size for foil and letterpress is 0.1 mm, but we usually achieve 0.15 mm or more for better results." Thank you, Tom: your catch started this.

- **Foil and letterpress lines:** design to 0.15 mm (0.43 pt); floor 0.1 mm (0.28 pt).
- **Gaps inside foil:** 0.25 mm target; 0.15 mm floor (draft until the partner confirms).
- **Raised foil / raised UV:** 0.3 mm target; 0.17 mm floor.
- **Below a floor:** PAY-ATTENTION flag and a precedent check. Never a block, never a customer warning on the number alone.
- **Before any redraw:** follow `claude/policies/art-fidelity-and-distillation.md`: keep the signature element, change only what the press can't hold, show any visible change side by side.
- When you see an AI file that thickened or simplified a customer's art for foil, thumbs-down it with "over-simplified" and say what should have stayed.

## Rules that never bend

1. **Never tell a customer** vendor or factory names, costs, margins, where things are produced, or which carrier hub we use. Customers deal with Peppermint, full stop.
2. **Never send source files** (vector, SVG, AI, editable PDF, plates) to a customer unless Austin has sold them a source package. Customers see rasters: renders, JPG previews, the flattened PDF proof.
3. **Quality problems get a reprint, not a refund.** Refunds, credits and discounts are Austin's call only.
4. **One voice per customer.** Before you write to a customer, check the thread for an agent hold or a recent agent message. If an agent owns the thread, leave an internal note instead of a second reply.
5. **Only Austin** touches Lovable, Stripe, pricing rules or new vendors.
6. **Hours:** keep logging through the Upwork tracker as usual, no manual time.

## Where things live

- **Quotes, Orders, Proofs, Files:** the admin sidebar, as today.
- **Review Desk** (`/admin/prepress-review`): every AI proof and print-ready file, waiting for a grade.
- **Agent Console** (`/admin/agents`): what the agents did, what they're unsure about, and a box to leave them instructions.
- **Live Chat:** the admin live-chat desk. When nobody on the team is around, the AI covers and hands back when you take over.

If a screen named here isn't in your sidebar yet, it arrives with the next site update; until then, work from the Taskmaster's list.

## Your role

**1. The Review Desk** (`/admin/prepress-review`). Every AI proof and print-ready package lands there. They already go out to the customer or vendor once the agent's own technical check passes, so nobody waits on you. **You grade each item within 24 hours.**
- **Claim** the item, then compare the customer's art, the AI proof and the master SVG side by side.
- **Use the layer viewer** to check each finish: CMYK, foil, spot UV, emboss, deboss, white, cut.
- **Work the checklist:**
  - text matches the customer's exactly;
  - QR codes scan;
  - trim, 3 mm bleed and safe area are correct;
  - colours are CMYK or named Pantone, one swatch per spot;
  - fonts are outlined;
  - every finish is vector, on its own correctly named layer;
  - foil and letterpress lines are 0.15 mm or more (floor 0.1 mm), gaps inside foil 0.25 mm or more (floor 0.15 mm), raised lines 0.3 mm (floor 0.17 mm); anything below a floor is flagged PAY-ATTENTION, not redrawn; knocked-out type in foil at least 10 pt medium/bold, type under about 7 pt stays in ink;
  - the customer's mark keeps its character: nothing thickened or simplified that the press can hold (`claude/policies/art-fidelity-and-distillation.md`);
  - there's generous spacing between letters and elements around foil;
  - the finishes suit the stock;
  - the geometry is clean (no wavy traced edges);
  - our Peppermint logo is on the proof frame.
- **Grade** 1–5 for precision, file cleanliness and taste/typography, and add reason chips.
- **Decide:**
  - **Pass**;
  - **Fix & pass**: upload the corrected file;
  - **Send back to the agent**: add chips plus one line on what it should be;
  - **Escalate** to Austin, for taste or spec questions only he can answer.

You'll get reminders at 20, 24 and 48 hours if something is waiting. Your grades count as training data for design precision and file cleanliness.

**2. "Our take" layouts.** When the agent thinks a customer's layout could be better (balance, alignment, breathing room, font, colour), it sends their version plus one or two of ours. Check that our take really is better and still technically perfect.

**3. Hands-on work still comes your way.** You'll still do file creation, file repair, vectorization and creative design whenever a job needs a human hand: rebuilding a difficult logo, a custom layout, a fix the agent can't make, or design from scratch. When a customer's files are already finished vectors (PDF, AI, EPS, SVG), check them rather than rebuild.

**4. Never send source files to a customer.** Vector and print files stay in-house.

## Your daily rhythm
1. Open the Taskmaster's email: your Review Desk items, oldest first, plus any design jobs.
2. Grade everything due today before starting new design work.
3. On every Send back or Fix, write one clear line of what was wrong. That line is what the agent learns from.
4. Questions: reply to the Taskmaster, which answers from the production rulebook, or escalate on the item.

## How we'll measure it
Reviews done within 24 hours, reprints caused by file issues (target: zero), vendor bounce-backs, and how often the agent's files pass first time over the weeks.
