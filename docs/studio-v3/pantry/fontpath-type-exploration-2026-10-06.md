# STUB: moved to Google Drive (housekeeper, 13 Oct 2026 00:46 UTC run)

**Drive:** `studio-v3__pantry__fontpath-type-exploration-2026-10-06.md`, id `1omNjUVyjnu9pwWemfa88Ikq84pA-mj-2`, folder "06 research, plans and status (closed)" (1Boo9rQYrEC-P6CISirqBri-AFtP-LS17). 4,912 bytes, md5-verified.

**What it was:** Fontpath scrape triage (131 unnamed alphabet strips, 106 posters) and type-seed tests, 6 Oct. Round 2 (GPT Image 2, alphabet-strip seed): 12/12 spelling, seeds' faces carried over; missing glyphs (digits, "&", punctuation) get invented. Next steps were a curated seed library and a two-step flat → product-render test, folded into PF-RECIPE-1.

**Austin's verdict (6 Oct, ~13:30 Berlin): canonical for Studio type — kept here word for word because it lives nowhere else yet (rule candidate for standing-overrides):**
1. **Scraped or unnamed specimens are valid seeds.** Any alphabet specimen image may be used as a seed reference for the image model, including foundry or marketplace previews we don't hold a font file for. We don't need to know the font's name.
2. **We never tell customers which font we used** or where to buy it. Our taste, system and service are the product. Customers only receive rasters (proof or render), per the source-files policy.
3. **If production ever needs the real font**, identify it later with a font-finder service and buy it then. That's not a reason to avoid a seed.
4. **Don't default to Google Fonts look-alikes.** They risk reintroducing the generic look Studio is built to avoid. The Google Fonts index is a fallback or control, not the main source of taste.
5. This supersedes the "words seed must be from a font we hold" production argument in the first version of this doc, and `type-library-v1.md` §6.1 "the clean path".

**Restore:** Google Drive `download_file_content` with the id above (base64), decode, write back to this path. Log row: `claude/housekeeping/index-2026-10-13.md` (Run 00:46).
