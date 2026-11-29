# Standing override, 2026-10-06 (Berlin morning): Art Read sets how much we touch their art; the render shows THEIR art

Austin, Cowork, on Austin Kilgore's letterpress save-the-dates, QR-2026-1299: "This one is really great… The quote seems appropriate and accurate. However, I'm wondering why the render reinvented the customer's text… We have no right, and it's very offensive if we start changing their artwork."

This is waiting to be merged into `standing-overrides.md`. Until then it ranks with that file's top blocks, together with `override-2026-10-06-build-to-their-art.md`; the two belong together. **Canonical policy: `claude/estimating-dept/art-read.md`.**

## Rules
1. **Art Read on every quote with art**, after opening every file and before the spec and the render. Score file state, design state and craft level. Pick a lane: 1 Hands off · 2 Polish · 3 Lift · 4 Rebuild. Write the `🎨 ART READ:` internal note line next to POSTURE. **No ART READ line, no send.** When unsure, pick the more hands-off lane.
2. **Lanes 1–2: the render reproduces their art exactly.** Every word, typeface style and position stays; only the materials change. Build the base from their own file, never by re-typesetting it. Production advice (stock, foil vs ink, a weight that won't hold foil) goes in the message, one line each. No "Our take" in Lane 1.
3. **Lane 3:** two renders, "As you sent it" plus "Refined", same words. Offer it as taste, never as a correction. **Lane 4:** we design it (fee ladder).
4. **Placeholders are narrowed.** Only phone, personal email, street address, ID/licence numbers, passwords and private QR codes get placeholders. Names on wedding and social stationery, dates, venues, company names and public URLs are design: keep them exact. *This amends casebook rule 2 and the 2026-10-03 "placeholder contact lines" items. Business cards keep placeholder phone, email and address lines; the name stays.*
5. **No vector rebuild before the order** for Lane 1–2 when we have a clean raster (≥ 2000 px) or vectors. Vectors come with the plates after payment. A pre-order rebuild is for Lane 3–4, where it is the pitch.
6. **QA hard fail:** any word, glyph or typeface style in a Lane 1–2 render that differs from the customer's flat.

## Worked example
- QR-2026-1299: spec and price were right ($875 / $975 / $1,075; dyed orange duplex, blind-deboss line poppies, matte cream foil back).
- The render used "Firstname & Firstname" in a serif instead of his script names, and dropped the URL.
- Corrected render queued for the quote-autopilot: `agent_inbox_notes` cdf1cc7d, plus a 🧭 note on the quote.
