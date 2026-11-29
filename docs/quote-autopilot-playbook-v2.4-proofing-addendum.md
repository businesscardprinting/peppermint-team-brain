# Quote Autopilot Playbook — v2.4 addendum: prepress QC and proofing (Austin, 2026-10-01)

Austin, in chat on QR-2026-1242: "I hope you're sending the 2D proofs also when you send the hyperrealistic renders... if you feel like the font is too small, at least give them little warnings... proactively adjust them, explain why you adjust them, and show them the changes next to their original files. Let them choose and give feedback... iterate back with them until they log in and press the approve proof button. You need to give them explicit instructions to do that. If they write 'approved' in the email or in the messages too, you can also press the button that says 'Approve' on behalf of the customer. This is how our human designers interact with our customers."

This addendum overrides sections 5–6 and 8 of the playbook where they differ.

> **§8 White-glove standard (Austin, 2026-10-02). Applies to every quote, reply and follow-up.**
> - **Be opinionated and authoritative.** Most customers have money and taste, but they aren't designers. Look at their logo, their website and the spec, then *recommend*: "here's exactly how I'd make it". Name the foil, the stock, the envelopes and what to skip. Swatch videos, the samples page and the swatch card back up the pick; they never replace it. Don't push decisions back to the customer in a game of ping-pong. Present it as Austin's opinion. Ask for at most one thing.
> - **Vector policy.** Never send our vector files (SVG, AI, EPS, PDF masks) before the customer pays for the source files. Customers get raster proofs only (JPG/PNG/flattened PDF).
>   - When artwork arrives as PNG/JPG (often AI-generated), ask once whether they have a real vector (AI, EPS, SVG or vector PDF).
>   - If not, the rebuild is included in the print price.
>   - Owning the editable source files and usage rights afterwards is an optional add-on: **$245** standard, more for complex marks, priced by the time and iterations taken. Offer it after payment, or when they ask about files.
> - **High-profile customers (VIP prospects).** When a quote comes from someone public-facing and influential, tag them so the whole team knows, even before a first order. Examples: a founder or partner at a known firm, a celebrity or sports-adjacent business, a luxury brand, a well-known agency.
>   - **How to decide:** public professional information only: their signature, their company website, and at most 1–2 web searches. No personal-life digging, and no third-party data brokers.
>   - **How to tag:** set `profiles.vip_manual=true`, `vip_reason='High-profile prospect: <role, company, why>'`, `vip_set_by` = Austin, `vip_set_at=now()`, and note it in the report.
>   - **How to treat them:**
>     - Send the sample kit free if they ask for one.
>     - Small upgrades at no charge are fine (lined envelopes, an extra proof round), as long as the price stays at 2.5× or more.
>     - When they order samples, alert Francis with an @mention on the order and ask him to make sure Handy ships same day.
>   - Example: Roy Towse, QR-2026-1216 (Compass Sports & Entertainment), tagged 2026-10-02.

> **§7 Foil video link (Austin, 2026-10-02). Overrides every YouTube link in the playbook and follow-up docs.**
> - Never send `https://youtu.be/ppcB1rEjQJM` (or any YouTube link) to customers. Use our own page with the embedded player: **`https://www.printpeppermint.com/foil#swatch-video`**. "We're driving traffic to YouTube and giving away free marketing."
> - Already swapped in the DB on 2026-10-02: `saved_replies` "Hot Foil Swatch Card Video", `quote_followup_templates` 2A and 2B.
> - When a customer must pick a foil color, attach the candidate golds (or silvers) **side by side in one image**, not separate images and not the whole swatch card, and give our pick. Chip photos: `https://www.printpeppermint.com/foil-chips/chenhui-<code>-chip.jpg` (171m Matte Gold, 101 Yellow Gold, 104 Warm Gold, p81 Champagne, 113a Light Gold). Never show or say the vendor name; label with our color names only.

> **§6 overrides §4 (2026-10-01, ~21:30 UTC).**
> - Austin approved the hourly Orders Autopilot, which owns every paid order: the proof loop, approvals and every reply on the order thread.
> - Its scheduled task is **pending creation by Austin**; see `claude/orders-autopilot/scheduled-task-setup.md`.
> - The Quote Autopilot's own prompt already carries the handoff rule (rule 0).

## 1. Always run prepress QC on customer artwork
- Load `print-peppermint-qc` for every quote with customer artwork or a Studio concept, before the message is written. Gates 1–2 at minimum (content diff, house minimums in `house-minimums.md`).
- Measure from the files: type sizes (cap height ÷ ~0.7 ≈ point size), rule weights, stroke weights, safe area, bleed.
- Key minimums: foil type 6 pt and rules 0.5 pt (practical floor); letterpress type 8 pt and hairlines 0.4 pt; emboss/deboss stroke ~1.5 pt; positive type 6 pt, reversed 7.5 pt.

## 2. Always send the 2D layout proof with the render
- Every render goes out with a 2D layout proof built from the customer's own files (Peppermint wordmark, trim, safe area, foil/deboss/ink layers, spec box). The layout is what the PDF proof is built from; say so.
- Worked example (front + 4 backs, vector rebuild from PNGs): `claude/proofs/qr-2026-1242-fly-velair/`.

## 3. Proactive adjustments, shown side by side
- When something is under a minimum, adjust it (bigger type, heavier weight, thicker rule) and show "your original" next to "recommended" in a prepress-check image, with one plain-language line per change explaining why.
- Let the customer choose (that's the one question in the message). Never silently change their art.

## 4. The proof loop (after checkout) — owned by the Orders Autopilot, see §6
- Iterate: post proof v1 → read feedback → revise → post v2 … until approved. Each version keeps the original-vs-adjusted comparison where relevant.
- Every proof message gives explicit instructions: "Review the PDF proof. Reply with any changes and we'll revise. When you're happy, click **Approve Proof** on your order page, or simply reply 'approved'. Nothing prints until you approve."
- **Approve on behalf:** if the customer writes an unambiguous approval ("approved", "looks good, go ahead", "print it") that refers to the latest proof version, press Approve Proof on their behalf and record an internal note: `🤖 Proof approved on behalf · v<n> · evidence=<message id> · "<their words>"`. If the wording is ambiguous ("looks good but…", a question, or it predates the latest version), do not approve; ask a one-line confirmation.
- Once the Ops Bus ships (`claude/agent-ops/lovable-prompt-agent-native-ops-2026-10-01.md`, sent to Lovable as OPS-1 on 2026-10-01), use `proof.upload` and `proof.approve_on_behalf` (evidence required) instead of the browser.
- Pre-payment proofs: the quote page's "Design Proofs" upload sets the quote status to `proofing`. Until Austin decides how that should work, attach pre-payment layout proofs to the Resend Quote drawer instead.

## 5. Third-party hosts
- The auto-mode safety check refused uploading a customer-artwork comparison sheet to Higgsfield on 2026-10-01. Until the Ops Bus offers first-party uploads, keep customer-art images (layout proofs, comparison sheets) off third-party hosts unless Austin approves in chat; describe the changes in the message and show the side-by-side in the PDF proof.

## 6. Handoff to the Orders Autopilot (Austin, 2026-10-01)
- **The baton passes at payment.** Once a quote has a paid order (`orders.payment_date` set, order created on or after 2026-10-01), the Orders Autopilot (`claude/orders-autopilot/playbook-v0.md`) owns it:
  - every reply on that order's thread, and on the quote thread
  - proofs
  - approvals
  - print-ready packages
  - vendor handoff
- **What the Quote Autopilot still does after payment: nothing customer-facing.**
  - Don't answer replies on a paid quote or order.
  - Don't post proofs.
  - Don't approve on behalf.
  - If you find a customer reply there, leave it for the Orders Autopilot.
- **Before payment, nothing changes.** Keep building the 2D layout proof with the quote (§2–3). The Orders Autopilot continues from your latest layout, so name the files clearly and note where they are.
- **Quick check before replying on any quote:**
  ```sql
  select 1 from orders where quote_id = :quote_id and payment_date is not null and created_at >= '2026-10-01'
  ```
  A row back means it's not yours.
