I18N-NATIVE-2 · Approve the slug map and switch on native addresses (with 301s, hreflang, sitemaps)

The i18n lane approves the I18N-NATIVE-1 slug map, acting on Austin's 14 Oct instruction ("everything needs to be translated… as if a German company set up this website"). Corrections are already written to `i18n_slug_segments` (source = staff):
- de die-cut → `gestanzt`
- pt die-cut → `corte-especial`
- es foil → `estampacion`, es hot-foil → `estampacion-en-caliente`
- pt foil → `estampagem`, pt hot-foil → `estampagem-a-quente`
- it foil → `stampa-a-caldo`
- nl letterhead → `briefpapier`

BUILD only, no publish. No crons or timers.

1. **Approve and decide the exceptions.**
   - Set every row to `approved`, except **case-study item slugs** (the segment after /case-studies/). Those keep their English slug in every locale: they are mostly client and brand names, and you found mistranslation risk. The /case-studies/ section word itself is translated (referenzen, realisations…).
   - Guides and blog post slugs **are** translated.
   - Rerun the collision check; it must return 0 per locale.

2. **Switch on routing, in one deploy.**
   - Every native path resolves to the same route as its English path. Every old `/xx/<english-path>` returns a 301 to its native path, query string kept (this includes /de/business-cards → /de/visitenkarten).
   - The language switcher, internal links, breadcrumbs, canonicals (self), hreflang alternates (all seven + x-default = English root), the six locale sitemaps, `llms-xx.txt` and JSON-LD URLs all use the native paths.
   - Validate hreflang reciprocity across all 1,431 × 7 and report the count of failures, which must be 0.
   - English URLs don't change.

3. **New content.** The on-save pipeline (I18N-ONSAVE-1) proposes and approves a slug at first publish using the same glossary. A published slug never changes silently; any later change writes a 301 automatically.

4. **Edge cache.** I18N-EDGE-1 keys include the build, so the new paths are cached fresh on publish. Make sure the 301s themselves are cacheable, and that the warm-up uses the native paths.

5. **Prove it.** Run these on the preview against the build:
   - 20 sample redirects per locale: old path → 301 → native path → 200, with German/French/… H1 and the canonical equal to itself.
   - The sitemaps list only native paths.
   - 0 hreflang errors.
   - The charge = display test still passes.

Report: commit, 301 count per locale, hreflang result, samples, and what needs Austin's publish (all of it, since it's routing).

Queue the remaining NATIVE work as separate jobs after this one (head/schema + English-string audit; search-written titles; local conventions + legal behind an OFF setting). Do not start them in this turn.
