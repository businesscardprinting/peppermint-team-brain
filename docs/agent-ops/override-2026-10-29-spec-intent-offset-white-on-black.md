# Override 2026-10-29: read specs for intent, decide the build for the client · white text on black = offset white (Austin + Hank, WhatsApp, PP-2026-0941)

## Austin's rule
- "Just because something is listed in a spec plan doesn't mean you have to take it as 100% concrete. It's more important to look at the aesthetic design and interpret the client's and project's intentions."
- "We need to decide on behalf of the client. We don't let the client decide here … Let's come up with a solid production plan that is without risk and maximizes the luxury visual look and feel. Then we can make that decision on behalf of the client, and they'll be happy. This is our service."
- "Anytime a plan like this lists ink on black paper, you and I know intuitively that we can choose pigment foil to represent ink … We don't always have to explain everything production-wise to the client."
- Customer-facing: we tell the client what changes in the look (e.g. "neutral white, not cream"), not the whole production story.

## Production facts (Hank, 29 Oct)
- **Uncoated paper usually can't be laminated:** the surface isn't smooth enough. Either stay uncoated, or start from a soft-touch / laminated stock.
- **Colour (CMYK or spot) can't be printed onto black paper.** Light colours on black need foil or **special offset white ink**.
- **UV coating isn't possible on uncoated black paper:** use thermography (clear raised thermo) instead. Austin: "Thermo raised ink clear is a great replacement for spot UV" on uncoated stock.
- **Small light text and QR codes on black:** Hank's **offset white** prints clearer and crisper than white or cream pigment foil, which goes jagged on small type. Offset white is a clean, neutral white, not cream. Warn the client when the design colour is warm.
- **Hank stocks black soft-touch paper, 330 gsm single layer.** Duplex two layers = 660 gsm for a thick card. Raised spot UV works on top of the soft-touch.
- Hank still has a roll of **cream pigment foil** (fine for larger type; not for fine text or QR).

## Austin's follow-up rules (29 Oct, later the same morning). These are house knowledge: never ask the vendor about them.
- **Colour on true black paper = hot foil stamping.** For an ink look, use non-metallic pigment foils (dried ink on a foil liner). No Pantone/spot or CMYK inks straight onto black paper.
- **Only exception: spot white offset ink** for text that must be white. It's an opaque, silkscreen-style white, usually a double hit (two passes). It's clean white leaning slightly grey and can't be warmed (Hank confirmed). Tell the client before the prints arrive.
- **Spot-UV look on uncoated:** flat = clear (transparent) hot foil; raised = clear raised thermography ink.
- **Raised spot gloss is fine on soft-touch laminated paper and on matte oil-coated paper.**
- **When Austin, present in the chat, tells an agent to send a customer message, send it.** Agent send guards (e.g. "a human replied in the last 6 hours") are for automated workflows. Mark the command `actor: {kind: "human", name: "Austin Terrill", via: "cowork"}` with a note that Austin asked.
- Where the rules live: memory `production-rules.md`; `curation_knowledge` (6 rows, source `austin-cowork-2026-10-29-ink-on-black`); Hank `white_ink` in `vendor_process_capabilities`; site and agent code via Lovable PRINT-RULES-1 (`umsg_01m638abk9f78b0058qfrk5d3h`).

## Applied to PP-2026-0941 (Derrick @ Novel Carry, 3,000 inserts)
- Stock: black soft-touch paper 330 gsm × 2 = 660 gsm. This replaces "single-ply black-dyed uncoated board + soft-touch laminate".
- Light text and QR pad: spot **offset white ink**, neutral white. This replaces "opaque cream ink (≈WG1C)".
- Bronze foil HF-CH-115 and the raised clear gloss N logo (on the soft-touch) are unchanged. 40 × 40 mm, R1 die, 2,000 First Run + 1,000 Standard.
