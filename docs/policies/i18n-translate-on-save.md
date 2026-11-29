# Policy: translate once, then only on save (no recurring i18n crons)

Owner: Austin. Set 14 Oct 2026 (Cowork, "i18n crons" chat). Canonical for every chat, agent and Lovable prompt that touches languages.

Austin: "We don't need to be constantly checking for content changing. We just need to take all our pages that are written in English, translate them one time... and then publish them... The only thing they need to be checking for is when new content is posted: a new landing page, a new blog post, a new product page. At the time of saving, we need to run the other translations and publish those language pages as well."

1. **One-time translation is done** (11 Oct bulk run, ~221k items, ~$155). Pages serve stored translations from Storage bundles; nothing is translated at request time.
2. **No recurring i18n timers.** No pg_cron job, scheduled task or poller that checks for content changes on a schedule. Don't re-enable or re-create `i18n-poll`, `i18n-bundles`, `i18n-autotranslate-nightly`, `i18n-public-content-nightly` or `i18n-public-content-refresh`.
3. **Translate on save/publish only:**
   - DB content (case studies, guides, blog posts, landing/spec pages, products): a trigger fires when a row is published or a published row's public text changes; only new/changed strings are translated into de, fr, es, it, pt, nl, and only the affected language bundles are rebuilt. Drafts never trigger.
   - Code content (pages, hubs, materials, UI, SEO, legal, email): extracted once on the first boot of each newly published build; unchanged builds do nothing.
4. **New products in every currency** come from the USD ladder through the shared whole-number rounding; nothing per-currency is stored.
5. **Failures don't retry on a timer.** English stays live, a Needs-you card appears, and "Translate now" on `/admin/translations` (or the next save) retries.
6. Translations use our own Anthropic key (no Lovable AI credits), $3 cap per save run, $30/month overall.
7. Exception: a manual "re-translate everything" admin action may use the batch API; its poller schedules itself and removes itself when the job ends.

Build: I18N-ONSAVE-1 (sent 14 Oct, `umsg_01m4wjmzete9nb3gnprnq5deag`). Status: `claude/i18n/00-status.md`.
