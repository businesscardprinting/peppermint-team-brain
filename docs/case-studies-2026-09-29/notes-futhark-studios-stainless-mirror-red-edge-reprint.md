# futhark-studios-stainless-mirror-red-edge-reprint — research dossier and fact-check

# Dossier: Futhark Studios — stainless steel card reprint

Slug `futhark-studios-stainless-mirror-red-edge-reprint` · cluster `story:cgi-studio-metal-card-reprint` (both checked unique against `raw/code-case-studies.tsv` and `raw/db-case-studies.tsv`) · renders key `futhark`.

## 1. Correction to the brief's angle
The orchestrator brief described the card as **matte black metal with white text**. The records say otherwise:
- 2025 contract proof (Drive `211323_Proof_v002.pdf`, id `1b23q1idKVNjrGaZDX7VkTK6itBG3Z-Pd`): **0.8 mm stainless steel, 85×55 mm, 1/8 in rounded corners. Front: sandblast + etch + mirror finish. Back: sandblast + etch + mirror finish + red colour + black colour. Edge: "Annodized Red Edge".**
- Austin's desk photos (2026-09-02, order PP-2026-0419 message attachments IMG_6932/33/34) show pale silvery-white matte cards, mirror-polished "See the unseen." and black mono contact text, thin red rim.
- The consultation booking note: "Would like the same **white** cards as I ordered the first time around". Turpal on the call: "these ones here, the white ones... gave the biggest effect".
So the study describes a **pale sandblasted (matte) stainless field, mirror-polished marks, black and red colour-filled etch, red edge**. No "white text": the "white" in the artwork file is the mirror-polish layer.

## 2. Facts and sources

### Client
- Turpal "Alex" Saytiev, Executive Producer / Founder, Futhark Studios. Profiles: `86695d3b-…` (alexsaytiev@futharkstudios.com) and legacy company profile `bb9e9615-…` (invoices@futharkstudios.com).
- Web (verified 2026-09-29, HTTP 200): https://futharkstudios.com/ — "SEE THE UNSEEN. Unlocking the power of CGI to bring next-gen stories to life." Studio Sweden, Trollhättan. Featured projects: "most wanted 2024" (EA), HELA, Longing Home; testimonials from Halo ITSM / McLaren F1, Blenders Eyewear, NFL UK (London Games 2024). Behance/LinkedIn: "CGI hyper-real film studio. We direct and produce cinematic announcements, trailers, and launch films for AAA brands, games, sports leagues, and culture icons." Behance lists Norway; site and Film i Väst list Trollhättan, Sweden.
- One-line bio used: CGI film studio in Trollhättan, Sweden making full-CG trailers, announcements and launch films for game publishers, brands and sports leagues.

### Orders and quotes (Lovable DB, SELECT only)
- **SP-16394** (legacy Shopify, created 2025-06-21, status delivered, USD): "211323 - 0,5mm Stainless Steel 85x55mm approx Mirror + Matte Finish Lazer Etching Annodized Red Edge Qty: 50". Note: line item says **0.5 mm**, both 2025 proofs say **0.8 mm**. The 2026 reprint says 0.8 mm. Study uses 0.8 mm.
- 2025 artwork (Drive folder `FUTHARK_NEW_LAYOUT` `1L_CG1MSPYUg-Pvb1ebQkoAxk_3RXocLk` and plates folder `1FFJwE7x4RO1bhkm6Z8dPD-jFrGcVCCD9`): three names in 2025 (Turpal, plus two colleagues), plates `211323_Front_mirrorFinish_v001`, `211323_Back_mirrorFinish_v002`, `211323_Back_RedEtch_v001` (red dot), `211323_Back_blackEtch_<name>_v002`. Proofs v001 (2025-06-25) and v002 (2025-07-14).
- **QR-2026-0613** "Metal Card Futhark", created 2026-07-07, converted. Specs: 0.8 mm stainless steel, "Mirror + matte finish, laser etching, annodized red edge", 85 × 55 mm, qty 50. (Price in record; not published.)
- **PP-2026-0419**, created 2026-07-08, EUR, status shipped (shipped_at 2026-09-16). Line: "0.8mm stainless steel — mirror + matte, laser etching, red border", qty 50.
- Consultation 2026-07-07 new_project, budget band $750–1,000 (not published), note above. Ticket ST-260706-004 is the calendar acceptance.

### Timeline (order/quote messages and order_events)
- 07-07 call (transcript below). Same day Austin sends invoice and a screenshot "Is this the correct address version?" — Turpal: no, sends `Business-card_Front.ai`, `Business-card_Back_v02.ai`.
- 07-08 Austin: "We are printing just your name TURPAL this 50 qty right?"; asks for photos of the correct production card; asks for fonts or outlined type (ABC Monument Grotesk Regular + Mono). Turpal sends fonts and photos (IMG_2026/2027, private bucket, not downloaded) and pays the invoice (event `payment_received` 07-08 10:53).
- 07-08 proof v1 uploaded; Turpal requests revision: the email username line should be in the mono cut.
- 07-09 proof v2 ("How about now?") approved by Turpal 16:25; shipping address changed by client 16:27.
- 07-10 Francis: in production queue, estimated completion Aug 2–5. Portal showed "approximately July 20".
- 07-25 internal: vendor paid + shipping (amounts not published). 07-30 internal: DHL Paket tracking noted **internally only**.
- 08-26 Turpal: "what is the status… It's now been over a month from the estimated date."
- 08-30 Francis: "Your package bounced back to us… Do you have an alternative address?" Turpal: he never got a shipped notice or tracking code.
- 08-31 internal: new tracking. 09-02 Austin (back from travel) finds three sets of cards on his desk, asks Sweden or Norway and whether these are old ones. 09-04 Turpal: correct address, only 50 for him; he guesses those are the earlier corrected versions.
- 09-10 Turpal: "Hello? Is anybody going to answer? Where are the correct cards?" 09-11 Francis: Austin has your cards.
- 09-16 Austin: "This was mailed DHL. Tracking: CY227400577DE" (client-visible). Events `shipment_created`, `shipment_tracking_added`.
- **Outcome unknown**: no delivery confirmation in DB as of 2026-09-29.

### Transcript (local `Turpal Saytiev - New Project - 2026_07_07 16_01 CEST.txt`; same as Drive Gemini doc `1PHhJzu-…`)
- 00:00:17 Austin: "we reprinted your thing a hundred times… we need to make sure we know exactly which version."
- 00:01:53 Turpal: second came back with a wrong address, third never received; "let's just get the first one again." Card: "mirror finish here… the white… a red edge." Austin asks if the red edge is anodized or painted; Turpal: looks painted; perimeter is silver; "I wish it could be red there."
- 00:02:46–00:03:38 Austin: "we had to experiment… they would coat an entire metal to be red… then I think they printed white to cover the red on the face… a really difficult backwards method just to try to get the edge to be red." "If you paint silk screen inks on metal, it'll scrape off pretty easily… the moment you start handling those, putting them in your pocket… it's going to flake off… take your really high class card and make it look kind of janky."
- 00:04:29 Turpal: package "in the border… at customs… maybe a few months." "The white ones… people are always impressed… 'Oh, wow. It's like heavy.'" Austin: "they're [0].8 mm."
- 00:05:24 Ship to Sweden instead of Norway; one set of 50; only his name.
- 00:06:20 price "same as before" (figure not published). "gigantic thread with like 99 messages"; Austin: support portal redone and "still needs a little massaging".
- 00:07:41 Austin: "in order to gain one little thing you're kind of losing another important thing… with paper it's a totally different ballgame. We have a lot more flexibility. But when it comes to plastic and wood and stainless steel, the production approach is totally different." "The wow effect is having the matte background with the mirror finish on the words."
- 00:08:36–00:09:44 NFC: "the signal can't reach through the metal." Options: glue metal to a PVC layer and sandwich the chip; chip sticker on the back ("a little less sexy, but it works"); carve a channel in the metal and set the chip, like a credit card's exposed gold chip. Plastic, wood, paper: sandwich the chip, scans easily. "We can load the data ourselves for you or… a free app called NFC Tools… write and read and also rewrite."
- 00:10:55 new digital proof, pay invoice, approve, then production.

### Research files (local)
`/home/claude/brief/futhark/files/`: proofs (`proof_v001.pdf`, `proof_v002.pdf`), plates, rasters (`ras/`, `ref_*.png`), client's re-uploaded 2026 proof v2 (`proof-v2.jpg`), Austin's desk photos (`IMG_6932-6934.jpg`, contain GPS EXIF and other people's names and phone numbers: **do not publish**), address screenshots.

## 3. Verified vs inferred
- Verified: spec (proof + quote), qty, one name, 0.8 mm (proof/quote; SP line item conflicts), dates above, shipping failure sequence, 09-16 DHL dispatch, NFC discussion, Austin's quotes.
- Inferred / unconfirmed:
  - **How the red edge is actually made** on the approved first run and on the 2026 reprint. Spec says "anodized red edge" (stainless is not anodized in the strict sense; likely a colour coat). Austin described one attempt (colour the blank red, print white over the face) as something "I think they tried". The client says the perimeter looked silver on the card he held. The study only says "red edge as on the approved first run" and quotes Austin's account as one route tried.
  - Whether the matte field on the reprint is sandblasted steel or a white print over colour. Proof says sandblast; Austin's anecdote mentions printing white. Study says sandblasted per proof.
  - "Shipped from Germany": inferred from DHL Paket / `…DE` tracking formats.
  - Whether the 2025 earlier deliveries (wrong address, customs hold) were Print Peppermint's fault: the client's account only.
- Not published: prices, vendor, vendor payments, addresses, phone numbers, colleagues' names, Austin's travel.

## 4. Open questions and risks for Austin
1. **Consent**, and specifically consent to the "What went wrong on our side" section. It is honest and names our failure (no tracking sent, parcel bounced, slow replies). Keep, soften or cut before publish.
2. **Delivery**: did the 09-16 DHL parcel arrive? Update "Where it stands" (and ideally get a real photo from Alex to replace the simulations).
3. **Red edge construction**: confirm what the first run and this reprint actually used (coloured coat vs anodized vs something else) and whether the cut edge or only the face rim is red. Copy is written to avoid a claim.
4. SP-16394 says 0.5 mm; proofs say 0.8 mm. Study uses 0.8 mm.
5. The three sets on Austin's desk: were they the 2025 corrected versions or extra runs of the reprint? The study says only "a set of earlier cards turned up".
6. Material tags: `metal_two_finish_combo` (primary) and `metal_mirror`. No ink ids (red/black fills have no Pantone). Techniques tagged: `laser-engraving`, `two-color`, `rounded-corner`, `edge-paint` (discussed and advised against), `nfc`, `hybrid-lamination` (discussed option, not ordered). Drop `edge-paint`/`nfc`/`hybrid-lamination` if you want tags to cover only what was produced.
7. NFC pricing was offered on the call; no record it was sent. The study says NFC "stays an option".

## 5. Images
11 final (10 generated + 1 client flat), 11 generations total (22 credits; balance was 596.97 before). One rejected: `8ed6ce00` (NFC diagram with signal arrows drawn through steel), fixed by edit `dd2a47f0`. See `images.json`. Plinth texture varies (some takes read as rough stone rather than honed basalt), accepted. Client mark appears in `hero`, `artwork-front`, `mirror-macro`, `tagline-macro`.

### Fact-check regeneration (2026-09-29)
Seven images first showed red paint on the steel cut edge, which is the build the study argues against. They were fixed with edit-from-prior-job so the cut edge is bare stainless and the red is a thin rim on the face only. The seven are `hero`, `mirror-macro`, `tagline-macro`, `thickness`, `finish-map`, `studio-seed` and `nfc-pocket`. That took 7 more generations (14 credits), for 18 generations in all. Superseded jobs: 2ed372b2, 6bb070f9, 5291a95a, ba88f603, d8109117, 5fa491cc, bf52e8ff.

## 6. Studio seed
**Pick: `studio-seed`** (three blank stainless cards: sandblasted matte field, one mirror-polished band, thin red rim on the face, bare steel cut edges; no client mark or copy). Starter brief:

> A stainless steel business card, 0.8 mm, 85 × 55 mm with 1/8 in rounded corners. The whole face is sandblasted to a pale, even matte, and the name or mark is left mirror-polished and flush, so it goes dark or flashes bright as the card tilts. Small type is etched and colour-filled in black, with one accent colour in the etch. No painted edges: steel doesn't hold paint. Keep the design to large shapes and clean type so the matte-and-mirror contrast does the work.

---

# Fact-check: Futhark Studios (2026-09-29)

Sources checked: full transcript (`Turpal Saytiev - New Project - 2026_07_07`), DB (PP-2026-0419 order_messages, order_events, proofs), client proof v2 (`proof-v2.jpg`), 2025 proof, Austin's desk photo, futharkstudios.com + /about (live 2026-09-29).

## Verified
- Payment 8 Jul (event `payment_received` 07-08), proof v1 revision request 07-08 (mono line), proof v2 approved 07-09 16:25, shipping address changed 07-09.
- Production window given as Aug 2–5 (07-10 message). Alex chased 08-26 ("over a month from the estimated date"). 08-30 "Your package bounced back to us". Alex: never got a shipped notice or tracking code (tracking was only logged internally, 07-30). 09-10 "Is anybody going to answer?". 09-16 DHL tracking posted by Austin's admin account. No delivery confirmation after that.
- 0.8 mm (Austin on call, proofs, quote), 85 × 55 mm, rounded corners, sandblast + mirror + black/red colour etch (2025 proof). One name, 50 cards. NFC: three builds, "a little less sexy", NFC Tools rewrite. Paint "flakes off… janky". "Matte background with the mirror finish on the words." Paper vs plastic/wood/steel line.
- Founder / executive producer (site /about: "EXECUTIVE PRODUCER / FOUNDER"). Trollhättan, Sweden. NFL UK testimonial (London Games 2024).

## Changes made to prompt.md
1. **Red edge corrected.** On the call Alex confirms the red is a rim on the face and the cut edge ("perimeter") is silver; he wishes it were red there. The proof and desk photo agree (red line around the face). Added this to "The idea" prose; decision 3 `chose` now "No painted cut edge. Keep the thin red rim on the face as the first run had it…"; specItem now "Thin red rim on the face, cut edge bare steel, as on the first run".
2. Client prose: "EA's Need for Speed" → "a Need for Speed trailer". The site lists it under EA, but Stash Media's write-up calls it a "Game Trailer Remake", so an EA commission is not established.
3. "the first thing they say is that it's heavy" / "the weight is what people mention first" / FAQ "usually the first thing" → softened. Alex said people are impressed and say "it's heavy", not that it is the first remark.
4. "What went wrong": cut the sentence about "a set of earlier cards turned up with Austin in Berlin". Records show three sets on Austin's desk, and nobody has confirmed what they were (Alex only guessed they were older versions). The sentence also added internal detail the reader doesn't need. The ownership lines stay: no tracking sent, the parcel bounced, slow replies.
5. "Where it stands": "Austin sent the fifty cards" → "Austin mailed the cards by DHL and sent Alex the tracking number". The records don't show which physical cards went out on 09-16 (see Q2).

## For Austin to decide
- **BLOCKER: the images show the wrong edge.** `hero`, `thickness` (and per their alts `mirror-macro`, `tagline-macro`, `finish-map`, likely `studio-seed`/`nfc-pocket`) show red paint on the steel cut edges, and the hero front has no red rim on the face. That is the build the study tells readers not to buy, and it doesn't match Alex's card. Regenerate these with a red rim on the face and bare silver cut edges, then rewrite their alts and captions ("thin red line along the cut edge", "red at both cut edges", "each card edged in red", "red edge" in the studio-seed and nfc-pocket alts). I left those alts alone because they currently describe the images accurately.
- Q2: what went out on 16 Sep? Was it the 50-card one-name reprint (the bounced parcel re-routed through Berlin) or the older three-name sets on your desk? Has Alex received them? Update "Where it stands".
- Consent, especially for "What went wrong on our side". It's honest and short now; keep it or trim it.
- Destination: on 09-02 you asked "Sweden or Norway?" and he answered "Yes, correct address", which doesn't say which. Confirm the parcel went to Sweden before keeping "Shipped within the EU, Germany to Sweden" and decision 5.
- "Screen ink… chips off, corners first" (decision 3, swap, FAQ 1) is general physics, not something you said on the call. Keep it if you agree.
- Red rim construction (colour coat vs etch-fill) is still unconfirmed. The copy avoids naming a method.

## Redaction / voice
No vendor names, prices or AI tool names in public copy (the vendor payment and the ~800 figure stay out). Roommate/colleague names and addresses stay out. Voice is fine, with no filler lines found.
