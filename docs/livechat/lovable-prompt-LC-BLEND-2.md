# LC-BLEND-2 · Lovable prompt (BUILD only, do not publish)

Send after LC-BLEND-1 has built. Front end mostly; no AI calls added. Rule: `claude/agent-ops/override-2026-11-05-livechat-blend.md`.

---

Upgrade the **live chat widget** (bottom-right, customer-facing) so it feels like real, fast human support and moves people to one clear next step. Extend the existing widget components; do not rebuild them. Excellent on mobile and tablet, though most traffic is desktop. Keep the email gate (guests give an email before chatting).

## 1. Presence line
- At the top of the open widget, one quiet line that tells the truth: when staff presence is live, "Bailey and Austin usually reply in a few minutes" (use first names of roster people currently present, max two, with small avatars if a photo exists in staff profiles); otherwise "We're offline right now. Leave a message and we'll reply here and by email."
- No "AI assistant" header anywhere. The small AI label on agent bubbles (LC-BLEND-1) stays.

## 2. Quick chips (first screen, and after the agent's first reply)
"Get a quote" · "Free sample pack" · "Book a call" · "My order". Tapping sends the text as the customer's message so the concierge handles it; chips disappear once the customer types.

## 3. Inline cards (rendered from the concierge's `cards`)
- **Sample pack:** short pitch + address form; on submit, create the request through the existing sample-pack flow.
- **Quote form:** opens the custom quote form prefilled with what the chat already knows (name, email, product, quantity, notes, uploaded files).
- **Book a call:** `/book` with the right person per call routing (Austin or Bailey), opened inline or new tab.
- **Order status:** order number, stage, tracking link if any (scoped to the signed-in customer or the chat email).

## 4. "Talk to a person"
Always visible (small text button under the composer). Tapping sends the human-request message, triggering the LC-BLEND-1 handoff.

## 5. Mic input
A microphone button in the composer for voice-to-text (browser speech recognition where supported; hide the button where not). Text lands in the composer for the customer to edit before sending.

## 6. Admin tidy
Fold the orphan `/admin/concierge` controls (mode toggle, grace, caps) into the Live Chat desk as a settings drawer; keep the old route redirecting.

## Tests
- Presence line switches with presence state.
- Chips send messages and hide on typing.
- Each card renders from a fixture and submits through the existing flow.
- Mic button hidden when unsupported.
- Mobile 390 px and desktop 1440 px screenshots in the report.

Run the full build and fix until it passes. **BUILD only, do not publish.**
