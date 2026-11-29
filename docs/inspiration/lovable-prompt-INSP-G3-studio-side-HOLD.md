# INSP-G3 (Studio-owned, HOLD): Studio-side wiring for the inspiration wall. BUILD. No publish.

**Status: HOLD.** Send it only from (or with a note to) the Studio V3 chat, after 15R-polish is resolved and after INSP-G1 is built: this job writes `inspiration_session_prefs`, which INSP-G1 creates. One Studio send at a time (ACTIVE-BOARD). This job touches `src/lib/studio-next/*` and `src/components/studio-next/*`. Don't touch `studio_brain` or pricing.

## 1. Gallery notice and "Keep private" (all visitors, free)
- **When the first finished render appears**, show one quiet line under it:
  > "Finished concepts may appear in our public inspiration gallery. We never show your contact details or the conversation. **Keep this private**"

  Clicking the link sets `inspiration_session_prefs.gallery_opt_out = true`. The line then reads "Kept private. Only you can see this." with an Undo.
- Record `notice_shown_at` the first time the line renders.
- Keep the existing EmailCard line ("We keep this conversation to prepare your quote"). It stays true, because the conversation is never published.
- In the customer portal (quote detail for a Studio-sourced quote), add a "Remove from gallery" action that also sets the opt-out. INSP-G1's sync then hides the card within 30 min.

## 2. Arriving from a recipe
- When `from=inspiration:<slug>` and `recipe=<card id>` are present:
  1. read the card (`inspiration_cards`; for `source='studio'` also the source `sn_concept_versions.spec`);
  2. lock the full recipe: paper, finishes, edges, size and colours (beyond what the URL params already lock);
  3. open with: "You're starting from <recipe one-liner>. Upload your logo or tell me your name and business, and I'll put it on this exact spec."
  4. lead with the logo upload.
- If the visitor changes the recipe, that's fine: the locks become preferences, not hard locks.
- Keep `from_attr = inspiration:<slug>`. INSP-G1 reads it for the "Made from this recipe" lineage.

## 3. After the first render: share moment
- Add a "Share" action on the concept (native share / copy link / WhatsApp).
- It creates an `sn_shares` row (table exists, no writer yet) with `price_visible = true` only when the price is the engine's firm price. That gives a private share link that works before the gallery picks the concept up.
- When the concept is live on the wall, show "Your concept is on the inspiration wall" with a link. Hide this when the session has opted out.

## Acceptance
- Opt-out works (the toggle, the DB row, and the card hidden on the next sync run).
- Recipe arrival works for one v1 card and one studio card: show the locks and the opening line.
- `sn_shares` row created and the share link opens.
- Screens at 1440 and 390.

## Report back
Files touched and credits. Then stop.
