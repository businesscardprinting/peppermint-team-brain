# Lovable prompt XLATE-AGENT-1 · agent replies in the customer's language email without a human preview

**Status:** written 23 Oct 2026 ~21:50 UTC (Cowork, Austin live). Send in the 06:00–12:00 UTC code window (queued with RENDER-DIRECT-1 for 24 Oct 06:07 UTC). Code change, no money, no pricing rule.

**Why (Austin, 23 Oct):** "Please don't hold the foreign language quotes. You can translate them and send them. I don't need to check them, and neither does Francis."

**What broke on 23 Oct:** two Ops Bus `thread.post` replies were written by the agent directly in the customer's language. Both stayed portal-only, and the customer was never emailed:
- QR-2026-1571 (German) failed with "Translation is not ready. Reply held."
- QR-2026-1547 (French) failed with "Preview the translated reply before sending."

The workaround on 23 Oct had three parts:
- set a staff `customer_message_languages` row;
- end the message with the exact desk sign-off;
- hide the stuck rows and repost.

---

## Prompt (paste below this line)

Fix: agent replies in the customer's language get held and never emailed. This is backend only, no UI change.

Two bugs, both found on 23 Oct in `src/lib/ops/engine.server.ts` `threadPost` (lines ~372–445), `src/lib/messages/translation.server.ts` `prepareOutbound`, and `supabase/functions/_shared/messageTranslation.ts` `assertCustomerReply`.

1. **Sign-off mismatch.**
   - `threadPost` calls `prepareOutbound`, which writes a `message_translations` row (status `bypass` or `ready`) whose `translated_text` is the text BEFORE insert.
   - The BEFORE INSERT trigger `a0005_desk_signature` (`apply_desk_signature`) then rewrites `quote_messages.message`: it strips and re-appends the desk sign-off.
   - `assertCustomerReply` compares `pair.translated_text !== text`, sees a mismatch and throws "Translation is not ready. Reply held."
   - Fix: right after the insert in `threadPost` (and in the order-message and support equivalents if they share the path), update that `message_translations` row so `translated_text` = the stored `message`, before `send-quote-message` is called. Do the same anywhere else a staff or agent reply is inserted after `prepareOutbound`.

2. **Two different language resolvers.**
   - `prepareOutbound`'s `threadLanguage` order is: staff `customer_language` → staff `customer_message_languages` → carried → `source_page` locale → `profiles.preferred_locale` → `quote.locale` → `en`.
   - `assertCustomerReply` uses: `customer_message_languages.language` → `thread.customer_language` → `thread.locale` → `en`.
   - When the profile says `en` but `quote.locale` = `fr`, `prepareOutbound` writes no row (it treats the thread as English), but `assertCustomerReply` sees French and throws "Preview the translated reply before sending."
   - Fix: export ONE resolver from a shared module and use it in both places. Also: if `prepareOutbound` decided "English, no row", it writes a `bypass` row anyway whenever the thread could be non-English, so the assert never asks for a preview.

3. **Policy (Austin, 23 Oct): agent replies never need a human translation preview.**
   - For messages whose `automation` starts with `agent:` (and for Ops Bus service callers), the assert accepts a `ready` or `bypass` pair whose text matches after step 1.
   - If the pair is `pending` or failed, retry the translation once. If it still fails, send the original text and log `translation_fallback` on the quote events. Never hold silently.
   - Staff composer replies keep the current preview behaviour.

4. **Surface failures.**
   - When `send-quote-message` fails after a non-internal message was already inserted, `agent_commands.result` must include `message_id` and `emailed:false`, so the agent knows the portal post exists.
   - Add the message to `unemailed_customer_messages` (already happens) AND post an internal note `📭 Not emailed: <reason>` on the thread.

**Self-test** (then report the results):
- (a) Ops Bus `thread.post` dry run on a quote with `locale='de'` and a German message with no sign-off → expect a pair `bypass` with `translated_text` == stored message, and an email sent.
- (b) Same on a quote whose `profiles.preferred_locale='en'` and `quote.locale='fr'` with a French message → expect an email sent, no preview error.
- (c) An English quote → unchanged.

Use a test quote on `info@printpeppermint.com` only.

**Rollback:** revert this commit. The data workaround still works (staff `customer_message_languages` row + message that already ends with "<p>Peppermint Estimators</p>").
