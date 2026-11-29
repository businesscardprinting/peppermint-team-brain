# Override 2026-10-23 · Foreign-language replies go out unreviewed · AI render text standard · no artwork never blocks a quote · holds are short

**Source:** Austin, Cowork chat, 23 Oct 2026 ~21:00 UTC. This override wins over older playbooks, charters and skills until the housekeeper folds it into `standing-overrides.md`.

## 1. Foreign-language threads
> "Please don't hold the foreign language quotes. You can translate them and send them. I don't need to check them, and neither does Francis."

- Agents write in the customer's language, or translate, and send. Austin and Francis don't preview first.
- Mechanics until XLATE-AGENT-1 ships (queued for the 24 Oct 06:07 UTC code window):
  - End the agent message with the exact desk sign-off `<p>Peppermint Estimators</p>`. The `a0005_desk_signature` trigger then leaves it unchanged, so the translation pair still matches.
  - If the email fails with "Preview the translated reply before sending", upsert `customer_message_languages (email, language, source='staff')` and repost.
  - Hide the portal-only stuck row (`is_internal=true`, prefixed "[Hidden: never emailed …]"). This avoids a duplicate.
  - Check `agent_commands.result.email_message_id` after every thread.post. `status='failed'` with a portal row means it was **not emailed**.
- Applied 23 Oct: QR-2026-1571 (DE, msg c43d50ae) and QR-2026-1547 (FR, msg 191c1a1e) both emailed.

## 2. AI render text standard (replaces "reject on any garbled text")
> "Some garbled text is okay … The Nano Banana renders are not meant to be proofs. They're production simulations … Proofs definitely need perfect text … we don't have to be super anal about every single AI image being 100% perfect … We use the AI as kind of an ego bait, an emotional hook."

- **Render QA rejects only these:**
  - the wrong product, colour, layout or finish;
  - a mangled logo or monogram;
  - a misspelled brand name in large type;
  - anything embarrassing.
- Small or fine lettering that is approximate is fine.
- Add one plain line when it shows: "Fine lettering in photos like these is approximate; your designer sets every word exactly in the proof, and you can revise as many times as you need."
- **Proofs** (anything the customer approves for print) still need perfect text and shapes. A human designer fixes them after the order.
- Applied 23 Oct: QR-1549, 1562, 1563 and 1581 were sent (they had been held by the old rule).

## 3. No artwork never blocks a price
> "If they don't have artwork, we still give them a quote, for sure. It's just to open up the conversation … They can send us the files, and we confirm the price once we see the design."

- Quote from the best-known specs. Say "we confirm the price once we see your files".
- Never hold a first quote waiting for art.

## 4. Holds are short
> "Why are Sophie and Brightco on hold? Those shouldn't be on hold either … Just send them."

- A Cowork or agent thread hold covers only the minutes it takes to send.
- Release it in the same session with `🤖 Thread hold released …` plus a handoff.
- A hold note left in place after the send is a bug.
- Sophie (QR-1573) and BriteCo (QR-1578): their quotes went out at 14:51 and 15:15 UTC and the holds were already released. Their images were checked: they are real NB Pro photos, so there was no re-shoot.

## 5. First-order 10% (closing tool, Austin-approved per deal)
- On QR-1569 (Brian, Ascenda Arc), Austin approved 10% off for a first order.
- Set it with `quote.set_discount` and approve it with `approve_agent_command` plus a `human_note` quoting Austin.
- The money lint blocks "% off" in the customer message. Write "Austin has lowered your quote … first-order price holds through <date>" instead.
- This is not a standing discount. Each one still needs Austin's yes, or the Closer's existing one-step-down rule (≥2.0x).
