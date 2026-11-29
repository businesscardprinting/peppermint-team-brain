# Override · 23 Oct 2026 · Same build, smaller size = same price (Austin)

**Rule (Austin, Cowork chat, 23 Oct):** when a customer orders a second piece with the same construction as one we've already quoted or sold (same plies, cuts, foil, deboss), only smaller, we charge about the same as the original. At most ~5% off, a "moderate discount." The cost comes from how complex the construction is, not from how much material it uses. If the new piece is **bigger**, we charge more.

**How to apply:**
- Anchor on the original job's price per tier and scale to the new quantity with the vendor's own tier ratio (e.g., the 250÷100 ratio from the vendor's quote). Then take up to 5% off.
- Don't price a small multi-ply / cut-pocket / foil+deboss card off business-card cost-book rows. That's how QR-2026-1562 went out at $695/250 when it should have been ~$1,450.
- If the computed multiple lands under the 2.5× floor only because the landed-cost estimate is low-confidence, it's still Austin's price. Log it in `human_note` as "Austin in Cowork".

**First use:** QR-2026-1562 Andy @ Washout seeding card (3.85 × 2.40 in, 3-ply 64pt), priced from the Artifact card PP-2026-0863 ($994/100) → **$945/100, $1,450/250**. Resent 23 Oct ~14:00 UTC (msg f88b9a31), replacing the 06:58 autopilot quote.

Fold into `claude/agent-ops/standing-overrides.md` at the next board run.
