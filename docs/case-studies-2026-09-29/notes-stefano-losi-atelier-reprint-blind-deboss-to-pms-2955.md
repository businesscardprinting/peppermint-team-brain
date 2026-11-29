# stefano-losi-atelier-reprint-blind-deboss-to-pms-2955 — research dossier and fact-check

# Dossier — Stefano Losi Atelier (PP-2026-0305 / RPP-2026-0305)

Slug `stefano-losi-atelier-reprint-blind-deboss-to-pms-2955` · cluster `story:reprint-blind-deboss-to-inked-letterpress` · renders key `losi`. Both checked unique against `raw/code-case-studies.tsv` and `raw/db-case-studies.tsv`.

## Sources used
- Transcript: `/home/claude/transcripts/txt/Stefano Losi - Current Order - 2026_07_24 18_14 CEST.txt` (Google Meet, 2026-07-24, 9:12 long). Same doc on Drive: `1XcWo0QY6vEtZXfu7UbqiN_YRAEJSMtBkVVMXOVVi96s`. A Drive search for "Losi", "0305", "ATELIER" and "Stefano" found no other consultation notes. No Gemini note exists for the 06-15 consultation. No designer folder or PRF was found for 0305.
- Lovable DB (SELECT only), profile `3bb7e819-aa77-4aea-b345-3fb1df4956a0`: `orders`, `order_items`, `order_messages` (48 rows), `order_events`, `order_amendments`, `proofs`, `production_files`, `files`, `consultations`, `order_source_files`.
- Files downloaded: the source PDFs `BC-Front_SL_PP-2026-0305.pdf` and `BC-Back_…pdf` (signed URLs), the client's WhatsApp photo (signed URL), and the visualizer PNGs (public; they duplicate the artwork). The proof PDFs are in a private bucket and were not fetched.
- Web: https://violentdancesfade.com (live, https, his art and poetry project site); https://stefanolosi.com (live, but a Squarespace "under construction" holding page); Dacia Gallery exhibition page http://www.daciagallery.com/exhibitions/2017-02-stefano-losi-solo-exhibition.php ("IMBER ARIDVS · ARID RAIN", 11 Jun – 16 Aug 2026, "introduces the first pieces from Stefano Losi Atelier, a sculptural jewelry project"); LinkedIn and Instagram search snippets.

## Timeline (verified)
| date | fact | source |
|---|---|---|
| 06-05 | Profile created; visualizer uploads of front, back and logo | profiles, files |
| 06-06 | PP-2026-0305 "ATELIER" placed. Front and back PDFs uploaded. Asks for dark navy "CMYK 94/81/53/67, HEX #06172B" | orders, order_messages |
| 06-06 | Asks whether his fine lettering will work as letterpress on cotton, with a **blind deboss of symbol, name and ROMA** on the back: "My concern is whether the fine lettering and delicate line work would produce a sufficiently crisp and visible result with either letterpress or blind deboss." Also asks about copper foil | order_messages |
| 06-08 | Proof v1 approved. Amendment misstated the stock as 32pt bright white with a gold foil edge | proofs, amendment e2e3da2b |
| 06-09 | He lists 4 options: 32pt cotton flat navy; 32pt copper foil; 48pt cotton navy letterpress both sides; navy-inked deboss back. Francis recommends Option 3 (48pt navy letterpress): "keeps your brand's navy (Option 2's copper would replace it entirely)" | order_messages |
| 06-15 | Consultation (no transcript). Internal note: spec becomes 48pt off-white cotton, 1 PMS letterpress deboss **289 U**, 1 blind deboss, edge foil removed. Proof v2 | consultations, internal msg |
| 06-16 | "the 48pt cotton letterpress with the blind deboss looks beautiful." He queries the price | order_messages |
| 06-19 | Austin corrects the price. Stefano: "My brand color is … Pantone: 2955 U. I noticed that the proof references PMS 289 U." Proof v3 in 2955 U is approved | order_messages, proofs |
| 06-23 | Paid; into production. Production files: PMS 2955 U front reference and a back "Letterpress Blind Deboss" die art | production_files |
| 07-20 | Shipped | orders |
| 07-22 | Complaint (web, long): (1) "@stefanolosiroma" printed as "@stefanolosiroma.com"; "I understand that I approved the digital proof … this change did not originate from the artwork I supplied". (2) The blind deboss is "much lighter than I expected. In particular, 'ROMA' is almost impossible to read … I had also been reassured that the deboss would be deep and clearly legible." (3) "letterpress impression on the front is somewhat uneven". Asks for a complimentary reprint with the back changed to "PMS 2955 U letterpress + deboss". Photo attached | order_messages |
| 07-23 | Francis: "We'll also arrange a complimentary reprint." Recommends a call with Austin | order_messages |
| 07-24 | Call with Austin (below). Reprint authorized and RPP-2026-0305 created (Austin, 18:04 UTC). RPP proof v1 uploaded 21:16 | order_events |
| 07-24 | Stefano confirms the back will be printed in PMS 2955 U with a deboss, since the proof still says "blind deboss". 07-25 Francis: "Yes, that's correct." Francis sends a discounted reprint invoice | order_messages, amendment a1f7e24e |
| 07-27 | Stefano (email): the proof "looks great, and I'm happy to approve it", but points out that a complimentary reprint had been promised. Francis: will check with Austin (away) | order_messages |
| 08-09 | RPP amendment **cancelled**. RPP proof approved (by Francis, on the client's written OK). Into production | order_events, order_amendments |
| 08-31 | RPP shipped. RPP `total_amount` = 0. `production_notes`: "Partially the deboss not low enough and partially the design file added something wrong." Production file: "Reprint Complete Set Plate" | orders, production_files |

## Call, 2026-07-24: what was said (read against the full transcript)
- 00:51: Stefano says the .com "was not in the artwork I uploaded … maybe automatically there is some sort of AI". He owns the approval: "My bad. I should have checked."
- 01:45: Austin says "this is why we do the proofs … but it shouldn't be that someone from our team or any kind of automated system is adding things that were not existing in the original artwork. So that's definitely an error on our part."
- 02:38: Stefano: the blind deboss is "very light … I love the idea, but it's too light". He would prefer the back "with the blue, the same as we did the front".
- 03:44: Austin checks the weight: 48pt, the heaviest. Stefano: "I love the paper … no problem about the color, the paper, the print". Austin: "It's too subtle."
- 04:33: Austin asks if the blue is right and dark enough. Stefano: it is the brand blue chosen by "the guys that are creating the strategy … letters papers and everything and boxes … 2955".
- 05:35: Austin: a designer will make a new digital proof; "double check it and make sure we didn't mess anything else up". Discount: "You don't have to pay full price … since part of this is on us." Stefano: "this time I promise I will read it carefully."
- 06:27: Austin: "I want you to be proud to hand out your cards and not embarrassed." He says the studio handles "250 to 300 projects a month … it's a human process".
- The Gemini summary is broadly right. It says "Management approved a full reprint with a discount"; the records later diverge (below). The last three minutes (kids, Paris, holidays) are left out of the study as private.

## Verified vs inferred
- **Verified:** the .com is absent from the uploaded front PDF (text layer: "stefanolosi.com · stefano@stefanolosi.com · @stefanolosiroma") and present on the printed card (client photo). The proof containing it was approved. The spec, stock, quantity and ink are as stated. The 289 U → 2955 U correction happened. The reprint spec, "Reprint Complete Set Plate" and the ship dates are verified.
- **Inferred, confirm with Austin:** "the reprint ran at no charge". Evidence: Francis's written promise on 07-23, the discount invoice cancelled on 08-09 with no payment, and an RPP total of 0. No message states it. The brief's angle said "discounted full reprint"; the records suggest it ended complimentary. The prose says "We withdrew the invoice, and the reprint ran at no charge."
- **Inferred:** "new plates for both sides", based on the production file "Reprint Complete Set Plate".
- **Not established:** where the .com was added (a designer in prepress, or a tool). Transcript and records don't say. The copy says "added on our side … in prepress" and doesn't name a cause. No process change is recorded, so none is claimed; only Austin's stated principle is used.
- **Not addressed:** the uneven front impression. It is mentioned once as something he raised, with no claimed fix.
- **Unknown:** whether he was happy with the reprint. Nothing is on file after 08-09.

## Redactions applied
- No prices, discount rates or amendment totals. No vendor names (the order has a "vendor_assigned" event; none is named).
- The client's email address is blurred on both images and appears nowhere in the copy.
- Left out: the UN job, the knighthood, the call's family chat, the 06-15 doctor/kids aside, and Austin's own family details. His website stefanolosi.com and handle @stefanolosiroma are shown, because the handle is the story.
- No AI tool names in the public copy. The client guessed "some sort of AI" on the call; that is not quoted.

## Open questions and risks for Austin
1. **Consent.** Stefano is named, and so is the mistake. Does he agree to be shown, and to his photo and artwork being shown (email blurred)? He was gracious but pushed back on the pricing, so ask before publishing.
2. **Pricing line.** Confirm the reprint was waived. If it was actually paid at a discount, change the "Making it right" paragraph 2 to say so.
3. **Real photos of the reprint.** Every other image is a simulation. A real photo of the RPP back in 2955 U would replace `inked-back`/`hero` and make the study much stronger.
4. `blind-flat` is the weakest image: the ghosted monogram drifted in shape. Swap 1 can be dropped if you prefer.
5. The "250 to 300 projects a month" figure is Austin's own and is published as context. Remove it if you'd rather not.
6. `clientUrl` is omitted. violentdancesfade.com is live over https but is his art project, not the Atelier. Add stefanolosi.com once it's live.

## Studio seed
Pick: **`studio-seed`**, a mark-free stack of 48pt off-white cotton with three hairline rules letterpressed in PMS 2955 U on the black plinth. It has no client mark or copy. Fallback: `thickness` (no ink, no mark).

Starter brief text:
> A business card on 48pt off-white 100% cotton, letterpressed in one deep navy, PANTONE 2955 U, pressed into the sheet with a clear bite. If there is a debossed mark, ink it; keep blind (inkless) debossing for broad, bold shapes only, never for hairline type or small letter-spaced words. No edge colour, square corners, 3.5 × 2 in. Quiet, atelier-like, one colour.

---

# Fact-check — Stefano Losi Atelier (PP-2026-0305 / RPP-2026-0305)

Checked 2026-09-29 against the full 2026-07-24 transcript, `dossier.md`, and the DB (SELECT only: `order_messages`, `order_events`, `order_items` for uid `3bb7e819-…`), plus a web check of his bio (daciagallery.com, LinkedIn/Saatchi snippets).

## Changes made to prompt.md
1. **Scope line**: said "must … appear in `/case-studies`", which contradicted `publishedAt: null` and the after-edit check. Now "once `publishedAt` is set it must appear…".
2. **Idea prose ¶2**: "that one was physics, not a typo" removed. The record doesn't support calling it pure physics. On 06-06 Stefano asked in writing whether his fine lettering would stay "sufficiently crisp and visible" as a blind deboss. On 07-22 he wrote that he "had been reassured that the deboss would be deep and clearly legible". The RPP `production_notes` say "Partially the deboss not low enough". It now reads "the impression came out lighter than he had been led to expect".
3. **"Why a blind deboss reads quiet" ¶3**: "Pressing harder isn't the answer. More depth changes how a card feels…, not how it reads" was not on record, and it contradicts our own production note. Replaced with a short, plain ownership line: he had asked beforehand, the impression was shallower than it should have been, and we should have flagged the risk. The hairline and shadow physics are kept.
4. **Decision 4 constraint**: same fix. It now says "A deeper bite helps, but hairlines still throw little shadow in flat light."
5. **Client bio**: "shown in New York, London and Milan" isn't supported. The source says he was "formed between Italy, London, and New York" and "exhibited throughout Europe and the United States". Changed to "shown across Europe and the United States".
6. **"What arrived" ¶1**: removed "the print clean". In writing he called the front letterpress "somewhat uneven". On the call he only said he had "no problem about the color, the paper, the print".
7. **"Making it right" ¶2**: cut the complimentary-then-50%-invoice-then-pushback sequence, which was internal inconsistency and a haggle told in more detail than the story needs. It is now one line: "The reprint ran at no charge, as our first reply to his complaint had promised."

## Verified (no change)
- The .com is absent from his uploaded file and present on the print. He approved the proof. Austin said on the call that neither the team nor any automated system should add things (01:45).
- "It's too subtle" (Austin, 03:44). The 2955 brand navy is for letterhead and boxes (04:33). "Proud to hand out your cards and not embarrassed" (06:27). 250 to 300 projects a month (06:27).
- The proof went 289 U → 2955 U (06-19). He listed 4 options, and Francis said "most elegant of the four" and that copper "would replace it entirely".
- The RPP proof was uploaded the same day (07-24 21:16). He asked about the "blind deboss" wording and Francis confirmed (07-24/25). The amendment was cancelled 08-09. RPP total 0 / line_total 0. Shipped 08-31. Qty 250.

## For Austin to decide
1. **Is the reprint back really inked?** The RPP `order_items.product_options` still reads "…1 blind deboss, back…", copied from the original. The inked back rests only on the approved proof and Francis's written "Yes, that's correct". "Where it stands" says it shipped in 2955 U. Confirm with the production partner, or better, with a photo of the reprint.
2. **No charge.** The "no charge" claim is inferred: the 50% invoice was cancelled and the total is 0. No message tells the client this. Confirm.
3. **Owning the deboss.** Edits 2 and 3 now say the deboss was partly on us. One more point, not in the copy: on 06-16 Stefano asked for a quote on navy letterpress on both sides with no blind deboss, and on 06-19 Austin replied that keeping the blind deboss was "the best aesthetic I believe". Keep, soften or drop the ownership line, but please don't return to "physics, not a typo".
4. The "250 to 300 projects a month … designers move fast" context is published. It is Austin's own line. Keep it or cut it.
5. The uneven front impression is mentioned but not resolved in the copy, and the record has no fix for it. That is acceptable, but he may notice.
6. There is no record of his reaction to the reprint. Consent should be asked before publishing (see dossier).
