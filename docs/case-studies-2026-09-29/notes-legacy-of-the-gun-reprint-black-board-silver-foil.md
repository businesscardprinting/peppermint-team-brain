# legacy-of-the-gun-reprint-black-board-silver-foil — research dossier and fact-check

# Dossier — Eric Olson / Legacy of the Gun (reprint story)

Slug: `legacy-of-the-gun-reprint-black-board-silver-foil` · cluster `story:reprint-photo-to-foil-black-board` (both checked unique against `raw/code-case-studies.tsv` and `raw/db-case-studies.tsv`; only near-hit is `ornate-key-gunmetal-foil-grey`).

Working files (downloads, refs, generations): `/home/claude/studies/eric-olson/files/` and `/home/claude/studies/eric-olson/gen/`.

---

## 1. Records

| Record | What it is | Source |
|---|---|---|
| Profile | `2587b5c1-02d6-4464-8f2f-53b161473985`, Eric Olson, created 2026-05-31. First sample-kit order was placed under an Apple private-relay address that never received mail (ST-260609-015). | DB `profiles`, `support_messages` |
| QR-2026-0480 | Quote request 2026-06-17: "48pt, soft touch black cards with raised UV on the name on the front… minimal and clean, non-flashy, understated yet dramatic and memorable." Asked about ivory edge paint. Two options quoted: 48pt Soft Touch White, 4/4, raised spot UV one side; and raised + flat UV. Status still `quoted` (the order was not placed from it). | DB `quote_requests` |
| QR-2026-0480 thread | Austin 06-17: offered a pearlized foil on the edges "to mimic that pearl handle", or painted edges; raised UV on name, flat UV across the pistol. Eric: scrap edge colouring, keep UV. | DB `quote_messages` |
| PP-2026-0387 | Ordered 2026-06-30. Line: "Custom Thick Business Cards — Paper: Soft Touch • Thickness: 48pt • Size: Standard 3.5 × 2", qty 500. Proof v1 → Eric flagged trim/safe area → v2 approved 07-01. Production files: CMYK front + CMYK back only (no UV mask on file). Shipped 07-20. | DB `orders`, `order_items`, `proofs`, `production_files`, `order_events` |
| Complaint 07-23/24 | "noticeably thinner" than the thick sample; print "not crisp and clean"; photos attached (Sony A7 IV, Lightroom); white edges vs sample's black edges ("an afterthought"). Francis referred him to Austin. | DB `order_messages` |
| Call 1 — 2026-07-29 17:30 CEST | Full transcript local. Diagnosis + new direction (below). | `/home/claude/transcripts/txt/Eric Olson - Current Order - 2026_07_29 17_30 CEST.txt`; Drive `1QhnSD_G1LSrL35XsPlADevcZiygSqXD_tyEGzR5hHMU` |
| RPP-2026-0387 | Reprint created 07-29 by Austin. production_notes: "Need to have 4 layers x 350g and will likely change specs to black paper with foil stamping." Line: "64pt black uncoated: matte silver foil 2 sides, black foil 1 side", qty 500, $0. Proof v1 08-01 (back shown as print) → Eric asked for foil both sides → v2 08-02, approved 08-04. Production files: Matte Silver Foil mask front + back. Shipped 08-26. | DB |
| Austin's proposal 07-29 | Image `silver+champagne+black-foil.png`: the revolver redrawn as an engraving in three foils (champagne grips, matte silver, black line work). Eric 07-29: "Definitely creative, but it's a bit too modern for the look I am needing" → black paper, sample-pack thickness, he removes the gun from the back, enlarges type front and back; asks whether white print is better on black. Austin: use non-metallic white foil, or preferably very light matte silver foil. | DB `order_messages`, `files` |
| Upgrade charge | Austin asked for a paper + foil upgrade contribution; Eric said it broke his budget and he'd rather cancel; Austin waived it 08-04 ("price difference upon future reorders"). **Figures redacted from public copy.** | DB |
| Complaint 08-31 | Run 2 "noticeably crooked, rendering the batch unusable"; 3 phone photos. Austin 09-03 asked about foil tolerance/partial refund; Eric: all crooked, asked for refund. | DB |
| Call 2 — 2026-09-03 15:02 CEST | Drive only (Gemini notes + transcript). Diagnosis: final guillotine trim. Offer: third run, quantity doubled to 1,000, express shipping, high priority, keep run 2, full refund if run 3 isn't right. Eric accepted. | Drive `1Hvke4P8GTtHgCVHEN7IbUrK98Qe6AicaYTmVZjt3yQc` |
| RRPP-2026-0387 | Created 09-03, proofing skipped, status **production**. Line: same spec, qty 1000. Austin note: "everything is perfect on the card, but the last stage of the GUILLOTINE CUTTER made front and back totally out of alignment." Francis 09-04: est. completion Sept 25–30. No shipment row yet. | DB |

Consultations table: 07-29 (re PP-2026-0387) and 09-03 (re RPP-2026-0387), both `current_order`.

## 2. What the calls establish (with timestamps)

**2026-07-29 call**
- 00:00:59 Eric: moved up from a mass-market printer's thickest (~32pt) card; bought our sample pack; loved "one of the super thick" cards; his cards came back "noticeably thinner"; lettering "didn't have those crisp lines… almost like a blur"; "I'm trying to convey top quality, high-end."
- 00:02:52–00:03:56 Austin: looked at the photos: the sample ("loft card") is "even fatter than 48 point… four layers"; "I think you did get 48 point"; "we can go heavier… we can fix that." On print: "This looks like it's digital printing."
- 00:03:56–00:05:03 Austin: "I'm not trying to prove you wrong. I need to get to the bottom of what particular things you didn't like and then figure out how press made it… which usually translates to a combination of either changing the digital design a little bit or changing the production approach."
- 00:05:03 Austin: without the photograph "we should print this with black paper, super fat, and then foil stamp your name and your logo and info in a very, very light matte silver or even a white non-metallic pigment foil… still going to have a little bit of imprecision… but a very clear contrast"; "we can't print straight full-colour inks onto a black paper. They won't show up."
- 00:06:25–00:07:32 Eric: velvet/soft-touch finish "got scuffed up and smudged pretty darn easily." Austin: laminate "shows fingerprints really easily… dust will stick to it because it creates a static kind of electric thing." Agreed to drop it.
- 00:08:26 Austin: apologised that the sample's thickness wasn't stated accurately; uncoated natural paper "has a different absorption rate" and would soften colours if the photo stayed.
- 00:09:52–00:10:48 Edges: first run had white edges; Austin: "It bothers me too. I don't like it… to get that photograph of that pistol on there, we have to use white paper as the base"; black edges would mean hand painting.
- 00:11:43–00:14:55 Austin proposes an illustrative, vector, foil version inspired by the engraving; "my opinion as a designer, the photograph is creating more distraction or noise than something a little bit more reduced." Eric: "less is more… understated"; open to a mockup; "if we even need to take the gun off completely… I'm open to exploring that. You talked me into it." Alt offered: black front / white back — Eric: all black.
- 00:14:55–00:16:00 Website: Eric has one; open to adding it.
- 00:16:00 Austin summary: fix thickness, swap soft-touch for "a more natural textured black paper", reinterpret the pistol for black + foil, mockup proof before reprint.
- 00:17:14–00:19:15 Sample-pack feedback: no key/legend for the thick card; Austin: sample pack renovated, curated designs each with paper/thickness/finish/foil, expected to ship "in the next two to three weeks."

**2026-09-03 call**
- 00:00:01–00:01:47 Run 2 crooked on every card (Eric checked 2–3 boxes with a ruler); front also slightly off but hidden by margins. Eric confirms run 1 was straight; its problems were thickness and blur.
- 00:01:47–00:03:37 Austin: "because they're all crooked in the same way… it's definitely in the very final stage… the guillotine cutter came down on all the cards"; foil drift "would look differently… one goes a little bit to the left and one goes a little bit to the right"; "you make the foil die, you get the paper set, you do the stamping, you line it up on the big press sheet, and then in that last final stage one little imprecision… ruins the whole batch."
- 00:03:37–00:05:14 Eric: third month, frustrated, leaning to cancel; but likes the cards, prefers bespoke over mass-market, likes supporting a small business. Slight cupping from cutting such thick board — not a complaint.
- 00:05:14–00:07:08 Austin offers fast standard product (not the same triple-thick black) — Eric: "I don't want to compromise." Austin: double the quantity to 1,000 if he'll wait; "if it really isn't perfect, I'll give you your money back." Eric: "I think that's fair."
- 00:08:04 Keep run 2, no need to mail it back.
- 00:08:50 Eric: "your recommendation of switching to the foil completely fixed that issue because there's that delineated line… that was a great recommendation… and then eliminating the image… all your recommendations came out. I'm thrilled with it."
- 00:09:42 Express shipping, high priority, Francis to update.

## 3. Client, verified online
- https://legacyofthegun.com — live, 200 (homepage carries a `noindex` robots tag; the About page does not). "Dedicated to preserving and presenting the stories behind the world's most historically significant firearms. Through film, photography, and exhibits…"
- About page: "Eric Olson is an award-winning firearms collector, historian, and exhibitor… recognized at major national events, including the NRA Annual Meetings… Serving on the Board of Directors of the Colt Collectors Association."
- YouTube @LegacyoftheGun; Colt / CCA Facebook posts show him interviewing Colt's CEO at the NRA Annual Meetings 2026 as "Eric Olson of the Colt Collectors Association."
- One-line bio used: "Eric Olson is a collector, historian and exhibitor of historical firearms who serves on the board of the Colt Collectors Association. Through Legacy of the Gun he documents significant firearms in film, photography and public exhibits."
- Not used: his day job (LinkedIn), home address, phone, email.

## 4. Verified vs inferred
Verified: the three runs and dates; specs as written on the order lines; production files (CMYK only on run 1; matte silver foil masks front/back on run 2); both call transcripts; Austin's three-foil proposal and Eric's rejection; website added to the back; quantity 1,000 and refund promise; run 3 in production.

Inferred / unconfirmed:
- **Run 1 raised UV:** the quote had raised UV but the order line and production files show plain CMYK soft-touch only. The study does not mention UV being printed.
- **Run 1 print method:** Austin said on the call "this looks like it's digital." The prose explains reversed-out type softness generally (paper showing through four inks). That mechanism is my explanation, not a stated diagnosis — Austin should sanity-check the "Why the type went soft" paragraph.
- **"Black foil 1 side"** on the RPP/RRPP order line: no black-foil production file exists (only matte silver front/back), and Eric's approved art has no black element. Probably a leftover from the three-foil proposal. Not tagged, not mentioned.
- **Caliper:** order says 64pt; Austin's note says 4 × 350g plies; on 09-03 Austin called it "triple thick". Copy says "four plies… about 64pt".
- **Corners:** not specified anywhere — spec says 3.5 × 2 in only.
- **Sample pack relaunch:** Austin said on 07-29 it would ship within weeks; I did not verify it has shipped. Copy frames it as the change we decided on, not as shipped.
- **Registry fit:** `uncoated_black_32pt` is the house black uncoated stock; the card is that stock built to four plies (no 64pt row). `soft_touch_32pt` stands for the run-1 soft-touch (actual run was 48pt). Both are flagged in the header comment; drop them if Austin prefers HOLD.

## 5. Outcome
Not final. RRPP-2026-0387 (1,000 cards) is in production, estimated Sept 25–30, express shipping promised, no tracking yet. The study says so and ends at "Where it stands." Update the last section when run 3 is in Eric's hands (and swap the real photo in for the hero if he sends one).

## 6. Open questions and risks for Austin
1. **Consent + timing.** This is a story about our failures with a named client. Confirm Eric is happy to be named and shown (his photos are used) — and consider holding publish until run 3 arrives straight. The prompt ships it as a **draft** (`publishedAt: null`) for that reason; flip it to a date when you say go.
2. **Refund promise in public copy.** The "Where it stands" section says run 3 is doubled to 1,000 and that he gets his money back if it isn't right. Keep, soften to "we made it right", or remove?
3. **Real photos.** `run-one-edges` (Eric's own photo, cropped to exclude another client's card lettering) and `run-two-trim` (Eric's phone photo; phone + email lines on six cards retouched out, website kept). Both need Eric's OK. The retouch is decent at page size but check it at 100%.
4. **Upgrade charge.** Copy says the reprint's heavier board and foil went through at no extra cost to him (true after the waiver). Remove if you'd rather not mention pricing at all.
5. **Pressman / vendor:** never named. Copy says "the pressman" / "production" only.
6. **"Why the type went soft" paragraph** is an explanation, not a transcript quote — confirm it matches what the vendor told you.
7. **Tags:** `uncoated_black_32pt` and `soft_touch_32pt` are nearest-family rows (see §4).

## 7. Studio seed
Pick: **`studio-seed`** — two blank four-ply black uncoated cards, one thin matte silver foil rule, on the black plinth. No client mark, no copy. It shows the exact material pairing the study lands on (black fibre + soft matte silver).
Starter brief: "Heavy black uncoated board, black all the way through the edge, with one matte silver hot foil. Understated, quiet, collector's-card weight: type small and widely spaced, no photograph, no laminate. Let the fibre and a single cool metal do the work."
Runner-up: `edges` (no mark, but it shows the defect side too).

## 8. Images
11 images in the study: 7 generated production simulations (hero, run-one-back, edges, final-front, type-compare, logo-macro, studio-seed), our own three-foil proposal mockup (sent to Eric 07-29), 2 of Eric's real photos (cropped / retouched), and 1 code-drawn diagram (trim-diagram, drawn exactly in PIL after two generated takes got the geometry wrong).
Generations: 10 on `nano_banana_pro` 2k (8 first round + 2 retries) = 20 credits. Account balance moved 582.97 → 334.97 during this session, but other agents share the account; this study's spend is 20. Rejected takes are listed at the end of `images.json`. See `images.json` for sources, job ids and QA notes.
Uploaded (stable, public) inputs: front art `03cbcc53…`, redacted run-one back `2f0b6e52…`, logo `1e2b02c1…`, proposal `e190f816…`, real photos `5495763d…` and `cb745f17…`, diagram `dd4d0fd1…` (all on d2ol7oe51mr4n9.cloudfront.net).

---

# Fact-check: Legacy of the Gun / Eric Olson (PP-2026-0387 → RPP → RRPP)

Checked 2026-09-29 against:
- the full 07-29 transcript (local)
- the full 09-03 transcript (Drive `1Hvke4P8…`)
- `dossier.md`
- the DB (SELECT only): `order_messages` 07-22 onward, order statuses
- the RPP artwork (front: ERIC OLSON / Collector of Fine Historical Arms; back: LOTG monogram with revolver, phone, email, website)

## Changes made to prompt.md
1. **Header comment, tag note**: the old note said the card was "that stock [32pt] built up to four plies (about 64pt)", but four 32pt plies would be about 128pt. Production note: "4 layers x 350g". The note now says four plies of 350gsm, with the 32pt row as the nearest registry row.
2. **Decision 3 constraint**: removed "32pt" from "Black uncoated 32pt board, built up in plies" (same arithmetic error).
3. **Client ¶2**: "printed cards with a mass-market printer for years" became "ordered … many times". He said "a lot in the past", not years.
4. **"What came back" ¶2**: the soft-touch complaint wasn't in his written list (07-23/24). It first came up on the call, so it is now introduced as "On the call he added one more". His written comparison was against the sample card, not his old cards, so the blur line now reads "next to the sample card".
5. **Decision 5 constraint**: "scuffed and smudged within days" became "easily". "Within days" was not said; "pretty darn easily" was.
6. **"Why the type went soft" ¶1**: "Run one was printed digitally" became "From Eric's photos, run one looked digitally printed". Austin said "this looks like it's digital"; he did not confirm it.
7. **Same section ¶2**: "a clear, delineated line" was attributed to Austin, but "delineated line" is Eric's phrase from 09-03. It now uses Austin's own words, "a very clear contrast".
8. **"The pistol" ¶2**: "more noise than meaning" became Austin's actual framing, "more distraction and noise than something reduced would".
9. **"Run two" ¶2**: "hidden by its wide margins" (not on record) became "though only a ruler showed it", which is what he said.
10. **"Making it right" ¶1**: "with the trim checked" became "with the trim flagged to production". That it was checked is a promise, not yet a fact.
11. **"Making it right" ¶2**: "never charged to him as an upgrade" became "went into the reprints at no extra cost". An upgrade amendment *was* sent on 08-03 and only waived on 08-04 after he said he'd rather cancel, so "never charged" was not accurate.
12. **Swap 2 why**: "too modern for a collector of antique arms" became "too modern for the look he wanted", his words.
13. **Section 24 heading**: "What we changed on our side" became "The sample pack", and "every piece" became "each piece". The new pack is on record only as Austin's 07-29 plan ("ships in the next two to three weeks"). Nothing shows it has shipped, so this is not claimed as a completed house change.

## Verified (no change)
- Three runs and their specs.
- Qty 500 → 1,000.
- Sample was four plies; "I think you did get 48 point".
- Laminate fingerprints/static (Austin, 07-29).
- White board needed for the photo.
- Three-foil proposal was sent the same day; Eric: "Definitely creative, but it's a bit too modern".
- Eric removed the gun and enlarged the type himself (07-29 message).
- He asked for foil on both sides: "It all needs to match".
- Guillotine diagnosis and the foil-drift contrast.
- The "you make the foil die…" paraphrase.
- Standard-product offer declined.
- Keeps run 2; express shipping and priority; refund if run 3 isn't right.
- Colt Collectors Association board seat (per dossier web check).
- RRPP still `production` (est. Sept 25–30), no tracking yet, so "Where it stands" is still true today.

## For Austin to decide
1. **Refund promise in public**: "if the third run isn't right, he gets his money back". It is accurate, but keep it, soften it, or cut it?
2. **"No extra cost" line**: it is true, but the 08-04 waiver said "there may be a price difference upon future reorders". Keep it or drop it. Either way, no figures appear.
3. **"Close to cancelling" / "third month"**: accurate (09-03 call and his 09-03 message asking for a refund). It shows his frustration plainly. Fine to keep for an honest reprint story, but ask Eric.
4. **Run one framing**: the copy calls white edges and soft-touch "misses" of run one. Eric himself said both were "not on you guys"; he chose soft-touch, and the edges followed from the photo. The copy doesn't blame him, but you may want to own less here.
5. **Sample pack**: has the new pack shipped? If it has, the section can say so. If not, it currently reads as "were already rebuilding".
6. **Timing**: RRPP should land about now. Consider holding publish until run 3 is confirmed straight, then rewrite "Where it stands".
7. **Named foils**: CHENHUI Pigment Opaque White / Matte Silver appear in decision 4. The brief allows registry foil names, but confirm those are the actual foils used, not just the nearest registry rows.
8. **Consent**: Eric's two photos are used, one of them retouched to remove his phone and email.
