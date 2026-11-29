# Override 2026-10-22 · Staff call the closing move; the agents execute it

Source: Austin, Cowork voice note, 22 Oct 2026 (Team Agent Desk lane). Fold into the top of `standing-overrides.md` on the next board run.

> "I want my team to be able to … come in to the little robot assistant and say, 'Hey, quote number so-and-so … we need to tweak the proof, or we need to update the price, or we need to offer them 10% off, or we need to give them a coupon' … They can actually prompt in the sequence, and then the agents execute their work."
> "We need to train our team to think like this … in this kind of agentic forward mindset."
> "We need to be monitoring [token burn] … giving them a credit budget, which I think we still need to keep."

## Rule
1. **Staff direct closing moves on quotes from the admin assistant.** The human reads the customer and calls the move (re-proof, re-render, re-price to a target, coupon, simpler option, sample kit, call). The agents build the whole pack. The human checks and presses Send. The assistant never sends to a customer.
2. **Worked precedent:** QR-2026-1498 Roberto @ Vatican Realty Group (21 Oct). One human call (simplify crest for foil, deboss everything, 250 $595 / 500 $695, keep the original as an alternative) → agents rebuilt proof, renders, prices and reply.
3. **Value before discount.** Moves that improve or simplify the build come before coupons.
4. **Authority ladder (defaults, owner-editable setting `closing_move_authority`):** staff apply at ≥2.5× landed and ≤15% discount; 2.0–2.5× or a >40% drop needs a written Why; under 2.0×, over 15%, refunds, credits and source files go to Austin as one Needs-you card with the full pack. These defaults come from Austin's stated pricing (2× floor, normally 2.5×; typical closing discount 15–20%, max 25%). Austin may raise the staff cap to 20%.
5. **One voice:** a staff closing move places a `🤖 Thread hold: staff:<name>` on the quote; Quote Autopilot and the Closer stay off it until released (24 h after the reply, or Release).
6. **Budgets stay** (Bailey $10/day, Francis/Tom/Aurora $5/day, $300/month team cap, 80% alert). A full move costs about $1–2.50.
7. **Training is part of the job:** every staff member gets the Closing Moves module (`claude/team/training/closing-moves-2026-10-22.md`, admin `/admin/training?doc=closing-moves`). Wins are credited by name on the Wins board.

Build: STAFF-ASSIST-10 (`claude/team-agent-desk/lovable-prompt-STAFF-ASSIST-10.md`). Status: `claude/team-agent-desk/00-status.md`.
