# Override 2026-11-05: who pays for a reprint, and the whoops discount (Austin, Cowork, on PP-2026-0860)

Austin, 5 Nov 2026: "In those cases where it's clearly, clearly, clearly the customer's fault, we offer them what we call our 'whoops' discount, which means they have to pay again, but they get a 40% discount... We only do reprints for free when it's determined that it's our fault or the vendor's fault, or it's a super high-profile client or multi-part. There are some exceptions. We decide sort of manually, but we don't automatically do a free reprint just because there's a quality issue."

Wins over `claude/policies/reprints-and-proof-text.md` §0 (10 Oct) and every older playbook line that says or implies "reprint at no charge" by default. Board run: fold a pointer into `standing-overrides.md`.

## The rule
1. **No automatic free reprints.** A quality complaint starts a fault verdict, not a free reprint. Every reprint records a verdict with evidence before any price is promised: `customer`, `ours`, `vendor`, `shared` or `undetermined`.
2. **Customer's fault, clearly → whoops discount.** A new reprint order at **40% off** (the customer pays 60% of what they paid for the items being reprinted). Standard shipping unless they pay for an upgrade. Send the invoice; nothing goes to the vendor until it's paid. This is now a standing price rule: no Ask to Austin needed for the 40% itself.
3. **"Clearly" means all of these hold:**
   - the error is in something the customer supplied, approved or changed (typo or wrong phone/email/name in a proof they approved, a change of mind after approval, their own file printed exactly as they asked);
   - our proof, renders and messages showed it honestly (nothing we built, chose or failed to warn about contributed);
   - a fair outsider reading the thread would say "that's on the customer".
   Any real doubt = not clearly.
4. **Free ($0) reprint:** our fault (file build, prepress, spec copied wrong, a warning we should have given, a render or proof that misrepresented the result) or the vendor's (vendor covers it per `override-2026-10-28-reprint-cost-split.md`; never say so to the customer).
5. **Austin decides by hand:** shared fault, undetermined, super high-profile clients, multi-part programs, anything in between. Needs-you Ask in the standard format (first name @ company, project, artwork, pick, default + deadline). The customer hears no price until he decides.
6. **No promise before the verdict.** Agents and staff never write "no charge" or quote a whoops price to the customer until the verdict and reason are recorded on the reprint (`order_reprint_facts.attribution` + `reason`). `ours` / `vendor` with measurable evidence → may promise $0. `customer` (clearly) → may offer the whoops price. `shared` / `undetermined` → Ask first.
7. **A promise already in writing stands.** Never retract a "no charge" the customer already has; flag it to Austin instead.
8. **Whoops wording** (house voice, short, kind, no blame words): what the approved proof had, that we'll reprint it at 40% off, the pay link, that it goes to press once paid.
9. **Who this binds:** Orders Autopilot, Quote Autopilot and Closer, the support-inbox converter, live chat, Bob, every Cowork chat, and the team (Francis, Bailey, designers).
10. **Admin build:** REPRINT-FAULT-1 (`claude/quality/lovable-prompt-REPRINT-FAULT-1.md`). The reprint tool already has a `whoops_40` price preset (used once, `customer_approved_as_is`); the build makes the verdict required and drives the price from it.

## First case
PP-2026-0860 (Krissy @ Honeysuckle & Hellfire, tone-on-tone name too dark under soft touch). Francis read it as her fault. Verdict: **not clearly her fault** (our ink build K65 on K97, no soft-touch warning, renders made it look clearer; she did approve proof v2, so partly shared at most). $0 reprint already promised twice in writing (3 and 4 Nov) → stands per item 7. Status: `claude/quality/pp-2026-0860-honeysuckle/00-status.md`.
