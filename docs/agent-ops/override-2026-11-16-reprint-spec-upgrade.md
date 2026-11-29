# Override 16 Nov 2026 (Austin): reprints and goodwill don't include free spec upgrades

Newest rule wins over older reprint/goodwill playbooks. Link from standing-overrides at the next fold. Policy home: `claude/policies/reprints-and-proof-text.md` and the quality policy.

## Rule
- A reprint or make-good is a service: we cover the cost of making the **same spec** again (our fault, vendor fault, or goodwill).
- If the reprint or rescue **changes the spec in a way that costs more** (thicker stock, foil added, extra foil side, more quantity, faster shipping tier, a different process), the customer pays the **retail upgrade difference**: what that upgrade would have cost on the quote at the time (our public ladder or the quote option difference), not our cost.
- Exception only when Austin says so in writing for that order (e.g. our own mistake caused the need to change the spec), or the upgrade is free to us.
- Small runs matter most: on 100-card jobs the upgrade difference can be a large share of the order, so never absorb it silently.
- Before any reprint or rescue is keyed, the agent (or Francis) compares the new spec with the paid spec. If it's an upgrade: send an order amendment for the retail difference (Ops Bus `order.amend`) with a one-line reason, or ask Austin (Needs you) if it's unclear whose fault drove the change. Never key the upgrade first and bill later.
- Record on the reprint: paid spec, new spec, upgrade yes/no, amount charged or waived and who decided.

## Case that prompted it
PP-2026-0923 Erika @ BeLighte. Checked 16 Nov: **no upgrade happened**. She paid $595 on 27 Oct for two cards from the start: 100 × 16pt soft touch with raised gold ($200) + 100 × 32pt soft touch with pressed gold foil ($395). Card 2 (32pt) shipped 13 Nov. Card 1 (16pt raised gold) missed her 12 Nov event and is being reprinted at the trade printer on the same 16pt spec (Francis, 16 Nov), plus 100 extra free card-1 cards (Austin's goodwill, option B). Nothing to invoice.
