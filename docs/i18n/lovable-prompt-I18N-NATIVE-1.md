I18N-NATIVE-1 · Every language site reads as native: translated URLs, meta, schema, units and local conventions

Run after I18N-EDGE-1 (purge and re-warm the locale URLs you change). BUILD only, no publish. No crons or timers; anything new runs through the on-save pipeline (`claude/policies/i18n-translate-on-save.md`).

Austin (14 Oct): each language version should look and behave as if a native German / French / Spanish / Italian / Portuguese / Dutch company built it, which happens to also do English. Not a translated English site. Markets: the EU first, plus the UK, Switzerland and Norway; English stays at the root for the US/CA/MX.

1. **Translated URL slugs.** Today it's `/de/business-cards`; it should be `/de/visitenkarten`.
   - Every public route gets a native slug per locale: hubs, product pages, finishes, materials, case studies, guides, blog, legal.
   - Lowercase ASCII. Transliterate umlauts and accents (ä→ae, ö→oe, ü→ue, ß→ss, é→e).
   - Use the market's real search term, not a literal translation. Examples:
     - de `visitenkarten`, `folienpraegung`, `letterpress`
     - fr `cartes-de-visite`, `dorure-a-chaud`
     - es `tarjetas-de-visita`
     - it `biglietti-da-visita`
     - pt `cartoes-de-visita`
     - nl `visitekaartjes`
   - Store a slug map per locale and generate it once with the same model and glossary as the translations.
   - New content gets its slug from the on-save pipeline at first publish. A published slug never changes silently: any change writes an automatic 301.
   - Routing:
     - Each localized URL resolves to the same route.
     - Every old `/xx/<english-slug>` URL 301s to its native slug, including query strings.
     - The language switcher jumps to the equivalent page.
     - Internal links, breadcrumbs, canonicals, hreflang alternates (English ↔ all six, plus x-default = English root), sitemaps, llms-xx.txt and JSON-LD URLs all use the native URLs.
   - Each page's canonical is itself. Hreflang must be reciprocal on every pair (validate all 1,430 × 7).

2. **Everything in the head and schema is native.**
   - `<title>`, meta description, og:/twitter: tags and image alt text are all in the locale. The live /de/business-cards meta description is still English.
   - The intro answer paragraphs (AEO capsules) and FAQ copy are translated.
   - JSON-LD per page:
     - `inLanguage`, localized `name` and `description`;
     - BreadcrumbList with native names and URLs;
     - Product/Offer with `priceCurrency` EUR (or the page currency) and whole-number prices from `roundPriceList()`;
     - FAQPage and HowTo in the locale;
     - Organization with `areaServed` (EU + UK/CH/NO) and `availableLanguage` (all seven).
   - Run an audit across the top 200 URLs per locale and report any string still in English. Translate the misses through the pipeline, $10 cap.

3. **Search-written titles and descriptions for the top 200 pages per locale.**
   - This is the I18N-2 item that was never run. Write them the way a native SEO writer for that market would: the head term first, a natural length, and no English word order.
   - Use the glossary terms above as the head terms.
   - $10 cap total. Report a sample of 10 per locale.

4. **Local conventions, so it doesn't read as a US site.**
   - **Units:** show metric first on locale pages, with inches second (e.g. "89 × 51 mm (3,5 × 2 in)"). Paper weight in g/m² where we know it.
   - **Number and date formats:** use the locale's own (1.234,56 €; 14.10.2026). Times in 24-hour format.
   - **Prices:** consumer prices on EU locale pages say "inkl. MwSt." (de) / "TTC" (fr) / "IVA incluido" (es) / "IVA inclusa" (it) / "IVA incluído" (pt) / "incl. btw" (nl), next to the price, as EU price-display rules expect. Business buyers with a VAT ID still see the note at checkout that VAT is removed.
   - **Shipping and delivery copy:** show the EU delivery times we already use, with no customs surprises for EU buyers. Never mention vendors, where anything is made or shipped from, or freight routes (firewall).
   - **Legal pages per locale:**
     - Check whether we have an Impressum-style legal notice for /de (and the equivalent for /fr, /it, /es, /pt, /nl) and a withdrawal-rights note. Personalized printed goods are exempt from the 14-day withdrawal right, but that must be stated.
     - Build the pages behind a setting that is **off**, prefilled from the Berlin seller block already entered for VAT invoices. **Don't publish any address until Austin approves it** (Needs-you card: "Legal notice for German-language site — approve name/address shown").

5. **Don't change** checkout, edge-function rounding, English URLs or English content. The charge = display test must still pass.

Report:
- commit and files;
- slug-map sample (20 per locale);
- 301 count;
- hreflang validator result;
- English-string audit before and after;
- meta samples;
- cost;
- what needs Austin's publish or approval.
