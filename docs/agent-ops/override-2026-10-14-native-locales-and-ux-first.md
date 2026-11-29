# Override · 2026-10-14 · Austin · UX first, and language sites that are fast and native

Source: Austin, Cowork i18n chat, 14 Oct ~07:05 UTC. Fold the 3 lines below into the top of `standing-overrides.md`.

1. **UX first, for everyone in the ecosystem.** Every decision (design, emails, quoting, order process, admin, vendor and fulfilment portals, resellers) is judged by whether it gives the most pleasant UI/UX for that user. Austin: "if we can do that, we're going to make a whole lot of money." A choice that trades user experience for builder convenience is wrong by default.
2. **Language pages are built once and served from the edge.** Never rendered per request for anonymous visitors. A locale page must load about as fast as its English twin (English ~0.16 s; locale was 3.6 s on 14 Oct, "a disaster"). Rebuild only on content save or publish (pairs with `claude/policies/i18n-translate-on-save.md`). Build: I18N-EDGE-1.
3. **Each language site reads as native.** It should look like a German/French/Spanish/Italian/Portuguese/Dutch company built it, which also happens to do English:
   - translated URL slugs (`/de/visitenkarten`), with 301s from the old English slugs;
   - meta, og, alt text, schema/JSON-LD, FAQ and AEO copy all in the locale;
   - market search terms for titles;
   - metric units, local number/date formats, VAT-inclusive price notes, local legal pages.
   Markets: the EU first (plus UK/CH/NO); English stays at the root for US/CA/MX. Build: I18N-NATIVE-1. Any public address or legal notice needs Austin's approval before it goes live.
