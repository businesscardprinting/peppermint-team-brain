# Override 2026-10-06 ~16:00 UTC (Austin, Cowork, on Christine @ Pristine Housekeeping, QR-2026-1287): rounded corners on the Quick Ship line, proofs before payment, act as Austin on every reply

Read with `claude/agent-ops/standing-overrides.md`. Applies to the Quote Autopilot / Estimating lead, the Orders Autopilot and any Cowork chat on a quote thread.

## 1. Rounded corners on the Quick Ship (4over) line
- **Raised spot UV and raised foil products on the Quick Ship line cannot have rounded corners.** (Already true for 20pt soft-touch raised foil, PR2-QS-01; now also raised spot UV.)
- If a customer wants rounded corners and the job stays on the Quick Ship line, move them to **18pt silk matte, full color 4/4, flat hot foil (1 or 2 sides), rounded corners, 500 minimum** (site product `essential-flat-foil`).
- Price it from **our own site ladder** (`src/lib/pricing.ts` productCatalog `essential-flat-foil`, variant `corners:rounded|foil-sides:both` = 500 $340 · 1,000 $370 · 2,500 $790; + flat spot UV = $390 / $420 / $940). Public ladder prices are floor-exempt. Real 4over cost isn't in the cost book yet: Francis confirms it when he keys the order.
- Expect many budget customers to drop the rounded corners once they see the 500 minimum: keep their square-corner option on the quote, unrecommended, so either path is one click.
- Foil colours on that line: gold, silver, rose gold, copper, white, red. "Champagne" → our warm gold.

## 2. Proof before payment on small Quick Ship / simple jobs
- On simple builds, send the **digital proof v1 with the quote** (rasters only, real Peppermint logo, every option shown front + back, foil/UV map). Keep revising proofs on the quote thread until the customer says "approved".
- **She/he must pay before anything is submitted.** Approval alone never triggers production.
- On payment the Orders Autopilot **does not send another proof round**: it marks the proof approved on the customer's behalf (cite their approval message on the quote), builds the print-ready package for the option they bought (often already prepared), publishes it as the PR package, and routes it.
- Quick Ship / 4over jobs: **Francis keys them into 4over by hand** until the 4over API is live (`areas/4over-order-automation`). @mention him on the order with the exact product spec.
- Never send vectors or print files to the customer (source-files policy).

## 3. Act as Austin on every customer quote reply (restated)
"Reply on my behalf. See how far you can get without scaring off the opportunity or upsetting them… close the deals, win the orders, get the money, improve quickly, and inject our experience and taste: specs, papers, materials, colors, proofs, renders, everything with a special creative touch."
- Reaffirms playbook v2.3 + charter: no waiting on Austin for replies; a reply to a customer is the default, a hold is the exception.
- Write in the austin-brand-voice v2 register (short, a pick, one question). The "Assisted by AI" fine print stays on every message: never deny being assisted if asked.
- Unfulfilled promises are the worst outcome: if a mockup or proof is promised, it ships the same run or the customer gets a real time.

## 4. How-to learned today (for every agent)
- **Private customer files that agents "can't open"** (bare `messages/quote-<id>/…` paths): post an internal `thread.post` (quotes) or `order.post_message` (orders) through the Ops Bus with `attachments:[{bucket:"quote-attachments", path:"…"}]`. The worker signs them and the saved message's `file_urls` hold 7+ day signed URLs. This unblocked QR-2026-1237 (Tiffany @ Cochran Firm), whose mockup had been promised 3 times and stuck behind Ask 851548b6.
- After opening customer files, write a JOURNAL `saw` step with `opened:true` for each file, or the Ops Bus blocks the customer send ("Customer sent files the agent hasn't opened").
- Side idea (not started): a tiny `agent_sign_files` RPC for scheduled tasks so nobody needs the re-attach trick.

## Worked examples (2026-10-06)
- QR-2026-1287 Christine: option added + resend `d08f7163` (render + both proofs), plan note on the quote, inbox notes to orders-autopilot and quote-autopilot.
- QR-2026-1237 Tiffany: navy mockup render + branded layout sent `6e80fdee`.
- QR-2026-1305 Lauren (freelance designer, out of budget): warm close + trade program invite `ea6a6306`, quote left open.
