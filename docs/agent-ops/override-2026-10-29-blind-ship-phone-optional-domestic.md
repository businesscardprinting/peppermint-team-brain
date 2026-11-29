# Standing override · 29 Oct 2026 · Blind ship-from: phone optional inside the US (Austin)

**Source:** Austin, Cowork chat, after Francis couldn't release PP-2026-0913 (Thomas @ AlphaGraphics) because the blind ship-from had no phone.

> "Let's make the phone optional for domestic shipments, and of course we require a monitored or verified return address with a name or business name or both. The phone requirement, I think, doesn't need to be that strict, so let's loosen that up."

## Rules
1. A blind-ship (white label) ship-from needs **a company or name (or both)** and a **real, monitored return address**: street, city, postal code, country, plus state for US/Canada. Returned parcels go there, so it must be an address the client actually checks.
2. **Phone: optional for US-to-US shipments.** Required only when the ship-from or the ship-to is outside the US (customs and the carrier need a contact). If a phone is given, it's kept and printed.
3. Staff never block a domestic release over a missing phone. Agents never ask a customer for one just to release a domestic blind order.
4. Supersedes the "phone always, US too" check that TRADE-BLIND-3 (migration 0535) added without a decision from Austin, and the BLIND-RELEASE-FIX-1 build (29 Oct) that followed it.

## Build
BLIND-RELEASE-FIX-1b (prompt `claude/admin-ui/lovable-prompt-BLIND-RELEASE-FIX-1b.md`): SQL `order_blind_ready` + client rules + picker wording. The SQL change works as soon as the migration is applied. The screen wording needs Austin's publish, together with BLIND-RELEASE-FIX-1. Status: `claude/command-center/inbox/2026-10-29-blind-release-fix-0913.md`.
