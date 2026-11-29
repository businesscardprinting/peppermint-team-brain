I18N-NATIVE-3 · Everything in the head and schema is native, plus an English-string audit (top 200 URLs per locale)

Run after I18N-NATIVE-2 (commit 71654262f, native addresses). BUILD only, no publish. No crons or timers: any translation runs through the on-save pipeline (`claude/policies/i18n-translate-on-save.md`) on our own Anthropic key. **$10 cap total.**

Goal (Austin, 14 Oct): each language site should read as if a German / French / Spanish / Italian / Portuguese / Dutch company built it. Today the visible body is mostly native, but the head and schema still leak English.

Live evidence: `/de/business-cards` has a German title, og:title and og:description, but the meta description is English and appears twice: "Custom business cards in foil, letterpress… From 29 € for 100; Standard ships in 3–4 business days., Custom business cards… From €29 for 100…". That means two description tags, or one tag joined from two sources.

1. **Head, per locale page.**
   - `<title>`, a single meta description, og:/twitter: title + description, and image alt text: all in the locale. Exactly one description tag per page.
   - Prices inside head copy go through the currency display (whole-number ladder, locale number format, e.g. "ab 29 €").
   - Every route gets a self-canonical, English included. NATIVE-2 found foil swatch pages (e.g. `/de/folienpraegung/crown-roll-leaf/crl-hologramm`) with no canonical at all; their H1s are still English too, so translate those as well.

2. **On-page AEO copy.** Translate the intro answer paragraphs (answer capsules) and the FAQ questions and answers.

3. **JSON-LD per locale page.**
   - `inLanguage`, plus a localized `name` and `description`.
   - BreadcrumbList with native names and native URLs.
   - Product/Offer: `priceCurrency` EUR (or the page currency), with whole-number prices from `roundPriceList()` that match the visible price.
   - FAQPage and HowTo in the locale.
   - Organization: `areaServed` = EU + UK/CH/NO, `availableLanguage` = all seven, contact email = the existing `SITE_CONTACT_EMAIL` constant (info@).
   - No vendor names, production or shipping locations in any of it.

4. **English-string audit.**
   - Scope: the top 200 URLs per locale (by sitemap priority/traffic). Check the raw SSR HTML: head, JSON-LD and visible text.
   - List every string still in English. Exclude brand/product names that stay English on purpose: Print Peppermint, Peppermint Studio, letterpress, client names in case studies.
   - Translate the misses through the pipeline, then rerun the audit. Report the before and after counts per locale.

5. **Address words with no translation.** NATIVE-2 left some segments English (e.g. `/de/luxury-business-cards`).
   - List every English segment still on a locale path (case-study item slugs excepted).
   - Insert proposed native slugs as `status = 'proposed'` rows in `i18n_slug_segments`. **Don't approve or route them**; the i18n lane reviews them and approves in SQL.

6. **Don't change:** URLs, routing, checkout, prices, English copy or edge-function rounding. The charge = display tests must still pass. The NATIVE-2 hreflang check must stay at 0 failures.

Report:
- commit and files;
- English-string counts before/after per locale, with 5 example fixes per locale;
- head samples for /de, /fr, /es business-cards and one foil swatch page per locale;
- one JSON-LD sample;
- the proposed slug list;
- cost;
- what needs Austin's publish.
