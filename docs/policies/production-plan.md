# The Production Plan: from the customer's ask to the press

Canonical policy. Austin, 15 Oct 2026, after reading the Francis / Hank WhatsApp thread (PP-2026-0654, 0676, 0766). Applies to every quote and order agent (Estimating / Quote Autopilot, Orders Autopilot / Prepress Desk, Plate Room, Order Concierge), every human (Francis, Bailey, Aurora, Tom) and every vendor handoff. Extends `claude/policies/intent-check.md` (what they asked vs what they bought) and `claude/policies/art-fidelity-and-distillation.md`.

> "Interpret what the client's request is and what their needs are, basically listen, and then convert that into a clear, actionable production plan, a set of specs." / "We're not just consulting and recommending the plan production-wise for the client, but we're also kind of negotiating on the client's behalf with production." / "That doesn't mean we have to change everything dramatically. They're always going to push back and complain."

## 1. What went wrong (15 Oct 2026)
| Order | What Hank / Francis got | What it cost |
|---|---|---|
| **PP-2026-0654** Aretha, 250 foil seals ($345 order) | Menu text: "Premium Metallic Foil (Gold / Silver / Bronze)", "Custom Blind Embossing", "Turnaround: 15 business cards". Handoff 14 Sep = a Drive link, no spec. | A pressman reads "foil" as hot foil, so Hank asked "is it a label?" and Francis asked "150g uncoated?". Never acknowledged, Hank says he never saw it. 31 days, three customer promises missed. The real build (Austin, WhatsApp): gold metallic label stock, blind emboss the logo, no ink. |
| **PP-2026-0676** Don, 1,000 Lit Band cards ($997) | Spec with a question mark ("Edges: Holo Foil?"), "White/CMYK Print" on true black soft-touch. Handoff 25 Sep = a Drive link. Package: proof labelled v4 inside the v5 file, RGB foil plate, "laser cut" label from a template. | Never acknowledged, Hank probably never saw it. Oct 16–20 window blown. Aurora found the package issues today. |
| **PP-2026-0766** Andy, 500 WaveCore cards ($195) | A rich spec and 5 plates, but the build (16pt, CMYK printed over silver cold foil + spot UV) is a digital cold-foil product. The agent routed it to Hank because it said "foil". | Hank couldn't open the files (inverted CMYK JPEG), then "no understanding of the finishing process". The 4over cold-foil (aqua foil) product is discontinued. 8 days lost; the approved build now has no producer. |

**The pattern:** the spec was a catalogue description, not a production plan; routing went by keyword, not by what the vendor's press can do; the handoff was a link or plates with no picture of the result; nobody asked the vendor to read the job back before we promised the customer a window.

## 2. The rule
1. **Every job gets one Production Plan, written by us, before the quote is sent and finalised before proof v1.** It is our professional interpretation of the customer's need, not a copy of their menu picks. The quote spec (customer words), the proof (what prints where) and the vendor packet (pressman words) are three views of the same plan. They never disagree.
2. **The plan is complete or it doesn't move.** Required, in pressman language:
   - **Route:** vendor + the vendor's own product or process name (e.g. "4over 18pt silk matte flat foil", "Hank: offset + hot foil + blind emboss, magnesium die"). Checked against the vendor's capabilities and live catalogue, not inferred from a word.
   - **Substrate:** stock name, weight/caliper, coating or laminate, colour, construction (single / duplex / triplex), and for labels: label face stock + adhesive + sheets or roll.
   - **Per side, in press order:** each operation (offset CMYK, spot PMS, digital, hot foil, cold foil, raised foil, letterpress, blind emboss, deboss, spot UV, raised UV, white ink/pigment foil, thermography), its colour reference (foil marketing name + code, Pantone U/C) and its plate file.
   - **Size, shape, corners, edges, die/cut, quantity per version, packing, in-hand date or "no hard date".**
   - **Our decisions:** each place we changed or simplified the customer's ask, and why, in one line each.
   - **Open questions: none.** A "?", a "Gold / Silver / Bronze" list, "White/CMYK", a template label or a typo is an open question. Resolve it with the customer (one question) or decide it ourselves and write it under "our decisions". Never pass a choice to the vendor.
3. **Simplify with confidence. Curate, don't regurgitate.** When the customer's ask and the physics disagree, we pick the build and say why, once, in plain words. Example: many colours on a solid black ground with black paper requested → either a reduced set of 1–3 hot foils (or white pigment foil) on true black stock, or full CMYK on white stock printed black. Never both half-way. Offer their original ask as the alternative with the trade-off in one line. Precedent and the House Spec still apply (a floor is a flag, not a block).
4. **The proof restates the plan.** Proof v1 carries the "what prints where" map (every plate named the way the plan names it, finished size, every ink and foil by code) and one photographic render of the planned build, seeded from the plates (≤ 2 renders per order, art-fidelity rule). The customer approves the plan, not just the art.
5. **The vendor packet tells the whole story.** Every handoff carries: the plan sheet (pressman language), the approved proof, the approved render(s), the plates/package, and the read-back question (item 6). Never a Drive link alone, never plates alone. The vendor copy of the proof and render has no customer name, company, email, phone, address or our prices in the header; the artwork itself is what prints. Until Hank lives in the portal, the packet also goes by email from info@ (or Francis on WhatsApp) and the order thread records that it went.
6. **Vendor read-back before we promise a window.** The vendor answers within 24 h with one of: *can make it exactly* / *can make it, but it will look different here: …* / *can't make it*. And: *is the render realistic? What will look different?* We post the customer's production window only after "exactly", or after a "different" has been accepted (a visible difference = a new proof to the customer first). Their judgement calls go back into the plan, so reorders start clean.
7. **We negotiate for the customer.** Best look and feel first, then the most cost-effective way to get it. A vendor's "it would be easier if…" is advice, not a rule: take it when it doesn't change what the customer approved or when it saves real money for the same look; push back when it waters the piece down. Vendor complaints don't rewrite house policy on their own; repeated, costly patterns do.
8. **Humans use the same plan.** Francis keys and chases from the plan sheet, not from the quote menu text. A vendor question answered on WhatsApp is pasted into the order thread the same day (agents can't see WhatsApp). If a plan is incomplete, Francis posts the gap on the order and the Orders Autopilot fixes the plan, not Francis.
9. **Firewall.** Vendor names, costs, routes and production locations never appear in anything customer-facing. Customers get rasters only.

## 3. QA hard fails
- A customer-visible spec or a vendor spec with "?", an "A / B / C" choice list, "White/CMYK"-style ambiguity, a template leftover or a typo.
- A plan without route, substrate (weight + finish), per-side operations, or quantity per version.
- A route whose process the vendor doesn't list (e.g. cold foil to a hot-foil shop), or a catalogue product that hasn't been re-checked since the quote when the quote is older than 30 days.
- A vendor handoff without the approved proof + render + plan sheet, or a Drive link as the only content.
- A customer production window posted before the vendor read-back.

## 4. Where it's encoded
- This file; the 15 Oct block for `standing-overrides.md` (inbox note `claude/command-center/inbox/2026-10-15-production-plan.md`); `curation_knowledge` + `feedback_events` rows (ids in `claude/production-plan/00-status.md`).
- Agents told: `agent_inbox_notes` to orders-autopilot, quote-autopilot, taskmaster (ids in the status doc).
- Platform: PLAN-1 (structured plan + validator + release guard) and PLAN-2 (vendor packet with proof + render + read-back), status doc.

## 5. Getting better (Austin, 15 Oct 2026)
> "This is something we got to get perfect, and it needs to get better and more intelligent, more clear, more accurate, more precise, more intuitive, more successful, and more profitable over time."
- Not a scheduled loop: the refinement happens in the work. Every plan's outcome is recorded (PLAN-3: first-time-right, vendor "different" notes, re-issued files, late days, reprints, realized markup) and repeated patterns come back as draft rules for Austin to promote.
- Every Austin verdict on a spec, a route or a vendor answer is written into this policy (or `curation_knowledge`) the same session. Keep this file short: replace a rule, don't stack a new one beside it.
