# Art Read: how much do we touch the customer's art?

Owner: Austin. Written 2026-10-06 (Cowork, after QR-2026-1299 Austin Kilgore's save-the-dates). Applies to the Estimating Department (every sub-agent), the Agent Quote Desk, Studio, and the Orders Autopilot / Prepress Desk at proof v1. Ranks with `claude/agent-ops/standing-overrides.md` (2026-10-06 Art Read block).

> Austin: "If it's a graphic designer or ad agency pro level… completely finalized and finished client artwork. We have no right, and it's very offensive if we start changing their artwork… We then need to identify cleanly the other cases where a customer probably needs a bit of help from us, or a lot of help, even if they don't know how to ask for it, or they're too afraid to ask for it, or they're too proud to ask for it."

## Why this exists (QR-2026-1299)
The customer sent finished vector-ready mocks: hand-script couple names, spaced caps lines, date, venue, URL. The quote and spec were right. The render was wrong: the agent applied the "personal contact details → placeholders" rule to the whole back. It set "Firstname & Firstname / MONTH DAY, YEAR" in a default serif and dropped the URL lines. On social stationery the names are the design, not contact data. For a designer, a render that re-typesets their work reads as "they didn't look".

No vector trace was needed. His PNG was 3744 px and clean. Exact-art base → material-only edit (casebook rule 2 recipe) would have done it.

## 1. The read: run it on every quote with art, before spec and render
Open every file first (an unopened file means stop; see the 2026-10-06 build-to-their-art block). Score three axes and write one line.

| Axis | Values | Signals |
|---|---|---|
| **File state** | `print-ready` · `clean-raster` · `rough` · `none` | Vector/PDF with bleed or "vectors ready"; ≥ 2000 px clean PNG/JPG; phone photo, screenshot, Canva export at low res, AI image with artefacts; no art at all |
| **Design state** | `final` · `near-final` · `draft` · `idea` | Real copy in place, consistent type system, production intent stated ("blind deboss, no ink"); vs lorem/placeholder copy, mixed fonts, "something like this" |
| **Craft level** | `pro` · `capable` · `amateur` · `ai-raw` | Pro: deliberate hierarchy, tracked caps, good kerning, restraint, a mockup that shows the process, an agency/studio email domain or portfolio (Firecrawl customer read). Capable: tidy but generic. Amateur: centred-everything, 4+ fonts, clip art, cramped margins. AI-raw: garbled glyphs, melted details, inconsistent line weight, stock AI look |

Also note the **customer's words**: "final", "locked", "my designer made this", "brand guidelines" → hands off. "Not sure", "can you make it look better", "rough idea", apologies about the file → they want help.

**Internal note line (mandatory, sits next to POSTURE):**
`🎨 ART READ: Lane 1 · files print-ready · design final · craft pro · signals: vectors ready, tracked caps, deboss mock · → render exact, no design changes`

## 2. The four lanes

| Lane | Who | What we change | Render | Quote message |
|---|---|---|---|---|
| **1 Hands off** | pro / capable + final, or the customer says it's locked | **Nothing in the art.** Only production calls (stock, process, foil vs ink) and invisible technical fixes (bleed, a hairline that won't hold foil), each named in one line | Their art, exact: every word, typeface, position. Only the materials change | One true, specific compliment. Production advice only. No "Our take" |
| **2 Polish** | capable + near-final | Technical prepress (vectorize, outline, bleed, minimum weights). At proof v1, at most one "Our take" layout | Their art exact. An "Our take" render only if it clearly earns it | One line: "Sent as designed; I'll tidy X for print." |
| **3 Lift** | amateur, or capable but cramped/unbalanced | Offer a refined version **beside** theirs, never instead of it | Two renders: **As you sent it** + **Refined** (same words, better hierarchy, spacing, type) | Frame it as taste, not fixing: "Here's yours as sent, and a version where I gave the names more room. Your call." |
| **4 Rebuild** | ai-raw, rough, idea, or no art | We design it (Prepress Desk fee ladder; logo design per the "no logo" rule) | Our concept rendered; their sketch shown as the starting point only if it helps | "Here's how I'd bring this to life." Fee line if it's a real design job |

Never in any lane: changing their words, names, numbers or spelling (flag a typo, don't fix it silently); recolouring their brand; swapping their typeface in the "as sent" version.

**When unsure between lanes, go one lane more hands-off.** Too much help offends a pro; a proud amateur can still say yes to the Refined option. The offer must never sound like a correction. "Too proud to ask" customers get the refined version as a *gift of taste*, not a critique.

## 3. Render rules by lane (amends casebook rule 2)
- **Exact-art base, always.** Build the flats from the customer's own file: crop their mock, or rasterize their vector at ≥ 300 dpi. Never re-typeset their words in our fonts for a Lane 1–2 render. Then run the material-only edit ("keep framing and every element of artwork exactly; change only the materials") with NB Pro at 4K. Or composite locally (comp_cards.py) and add realism.
- **Vector rebuild before the order? No**, unless the only file is low-res or rough (Lane 3–4), where the rebuild is the pitch. Lane 1–2 vectors come after payment with the plates (PREPRESS-LAW v1). A quick Recraft `vectorize_image` is fine if it helps a low-res Lane 2 render hold its edges.
- **What counts as private data (placeholder it), narrowed 2026-10-06:** phone numbers, personal email, street address, licence/ID numbers, passwords, QR codes to private pages. **What is design (keep it exact):** names on wedding and social stationery, dates, venue/city, company names, brand marks, public web addresses, taglines. Business cards: the person's name stays; phone, email and address lines get placeholders (unchanged from QR-2026-1272).
- **Render shows the spec, all of it:** the stock and its colour and texture, the process (deboss walls, letterpress pillowing, foil grain), the ink and foil colours, edges, thickness/duplex, and any upgrade we're pitching even if they didn't ask (label it as the recommendation).
- **QA (hard fail):** read every word in the render against their flat at 100%. Same words, same typeface style (script stays script), same positions. One wrong glyph = regenerate or composite.

## 4. Journal and learning loop
- Until JOURNAL-1 is built: the `🎨 ART READ` line is the trace. Once `agent_trace_steps` exists, write it as `step_kind='assumed'` (or `decided`) with `headline` = the line, `confidence`, and `alternatives` = the lane not chosen.
- Graders (Austin, Bailey, Tom, Aurora) thumb the lane: chips **"Should be hands off" · "Needed more help" · "Lane right"**. They go into `feedback_events` (dimension `art_read`). The weekly tuner moves signal weights.
- Golden set seed: QR-2026-1299 (Lane 1: finished pro stationery; the render must not touch the type). QR-2026-1298 (Lane 1: finished print package; the build follows the art). QR-2026-1270 (Lane 3/4: concepts welcomed).

## 5. Later (in IDEAS-INBOX, not built)
ART-READ-1 (Lovable): store `art_read jsonb` on `quote_requests` (lane, three axes, signals, confidence). Show it as a pill on the admin quote page. Have the Ops Bus refuse a quote send whose render has no exact-art QA tick on Lane 1–2.
