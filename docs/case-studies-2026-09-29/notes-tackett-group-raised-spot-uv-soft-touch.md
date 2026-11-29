# tackett-group-raised-spot-uv-soft-touch — research dossier and fact-check

# Dossier: Tackett Group (Ben Tackett) — raised spot UV on soft-touch

Slug `tackett-group-raised-spot-uv-soft-touch` · cluster `story:realtor-raised-spot-uv-soft-touch` (both checked unique against `raw/code-case-studies.tsv` and `raw/db-case-studies.tsv`) · renders key `tackettGroup`.

## Sources read
- Transcript: `/home/claude/transcripts/txt/Ben Tackett - New Project - 2026_08_05 17_06 CEST.txt` (full, 00:00–12:59). The 16:59 file is a 20-second stub. Drive has the same two Gemini docs (`1kSPzG_6AKwxgr3LfwlCGFtGa3egrF1vkCvVTLqSmico`, `1LEemMnJjv8tDCpAiE8PjoNfoGPx-HOHalvqoaVAQoI8`); no other Tackett notes on Drive.
- Lovable DB (SELECT only): profiles `9de16e3c…` (ben@tackettgroup.com) and `5e13aec7…` (yahoo); quote `QR-2026-0845`; order `PP-2026-0522`; order/quote/ticket messages; order_events/quote_events; shipments; proofs; production_files; files; visualizer_sessions; consultations.
- Files downloaded: 4 identical visualizer front/back uploads (public bucket), inline message images (same two PNGs), logo `.ai` and `.eps` (signed), headshot JPEG (signed; iPhone original 4284×5712 with GPS EXIF — NOT uploaded anywhere, not used).
- Ben's Drive folder "Business Cards" (`1v66mRJOAJAOFjSo_JrGevtVC5GUEvDCo`, his share) — metadata only; contents not listable. Likely the same front/back photos he pasted inline.
- Web: https://tackettgroup.com/ (live, 200), HAR.com agent page, Monument Realty agent page, Facebook, Zillow (search snippets).

## Timeline (verified, DB timestamps UTC)
| when | what | source |
|---|---|---|
| 08-04 13:10 | Ben uploads his current card (front + back) through the site visualizer, 4 sessions. Auto-request text: 19pt soft-touch + blue foil back + blue edge paint, and 16pt soft-touch + raised spot UV back. His note: "I want 500. Would prefer soft touch with raised spot UV. Thicker stock if possible" | `quote_requests.description`, `visualizer_sessions` |
| 08-04 19:22 | Austin sends first offer (QR-2026-0845) | `quote_messages` |
| 08-05 04:28 | Consultation booked (budget range $250–500, new_project), 2 PNGs attached (private) | `consultations`, `consultation_files` |
| 08-05 ~15:06 | Call (13 min) | transcript |
| 08-05 15:16 | Ben emails logo .eps/.ai + headshot (ST-260805-024) | `support_messages` |
| 08-05 16:37 | Austin: "couple options on the business card, I dropped the colored edges to bring the price into your budget … 2 options for the pocket folders, the 2nd one is glueless with 1 pocket and no bcard slits" | `quote_messages` |
| 08-06 04:24 | Ben orders option 1: 500 × 20pt Soft Touch Matte, 4/4 CMYK, Raised Spot UV front & back. Paid. (= 23:24 CDT on 08-05) | `orders`, `order_items`, `order_events` |
| 08-06 | Ben: quote link says unavailable. Austin: "Good catch on the error — that was on us"; link fixed, 32pt + both folders still available at same pricing | `order_messages` |
| 08-06 / 08-09 | Team asks for a written layout brief ("Are we rebuilding your old card exactly and just changing the logos … Or we need EXP in there?"). Ben: "It's the same card. No exp logo. Just like i have it in these photos" + Drive folder | `order_messages` |
| 08-10 10:09 | Proof v1 (designer Michael) | `proofs`, events |
| 08-11 04:08 | Ben: "the line between Farm & Ranch and Luxury should be straight. Can you raise spot UV the phone number as well?" | `order_messages` |
| 08-11 04:25 / 04:26 | Proof v2 uploaded; Ben approves one minute later | `proofs.approved_at`, events |
| 08-12 | Ben changes shipping address; production package uploaded: Front/Back CMYK + Front/Back Raised SpotUV masks (v002) | events, `production_files` |
| 08-13 | Into production queue, est. completion Aug 21–24 | `order_messages` |
| 08-19 | Shipped (UPS; tracking in DB, not published) | `shipments`, `orders.shipped_at` |

Order total and all quote tier prices are in the DB — NOT used in copy. Qualitatively: the 20pt/500 option came in under Ben's stated per-card figure; the 32pt/500 option did not.

## What was quoted (QR-2026-0845, current options)
1. Standard Business Cards — 20pt Soft Touch Matte, 4/4, Raised Spot UV F&B (250, 500) → **ordered, 500**
2. Ultra-Thick — 32pt Soft Touch Matte (Duplexed), same finish (250, 500, 1000)
3. Standard Presentation Folders 9×12 — 14pt Premium Uncoated Cover, no coating, 2 × 4" pockets, 4/0 outside & pockets, horizontal business-card slit right pocket (250, 500, 1000)
4. Custom Presentation Folders 9×12 — 16pt C2S, 4/4, no-glue single pocket, no slits (10–250)
No raised-UV folder option exists in the quote record.

## Transcript facts used (paraphrased in prose)
- 00:00:55 Ben: wants "a cooler business card", smoother/"silky" card, raised logo back, raised name and phone front; doesn't want to spend a dollar a card; "less than 50 cents per card" (published only qualitatively); thick stock nice but not required.
- 00:01–00:02 Austin: four-colour because of the photograph and coloured logos, "Otherwise I would take you down a route with spot color printing"; raised spot UV "is a popular finish. It's easy to do. It pairs very well with" silk matte ("if you bought anything from Apple … their packaging comes in this kind of silky matte laminated paper") and soft-touch/velvet ("I say it feels like rubber … a weird mix of the hairs of a peach and … a rubbery kind of feel").
- 00:02:59 20pt with raised spot UV "at a very cost-effective price point"; quote double thick alongside "just so you can see the difference"; one vs two sides of UV "pretty marginal".
- 00:04–00:06 hi-res files: logo AI/EPS, original iPhone headshot, run photo through restoration for clarity; Ben says the Monument logo was put onto the old lockup with AI (paraphrased as "software").
- 00:06:46 quote → order → designer rebuilds and repairs → digital proof.
- 00:07–00:10 folders: min 250, his logo + Monument's logo, black on white, cheapest paper ("natural is fine"; uncoated "you can write on … with a pencil"), two pockets, card holder right pocket, 9×12 for 8.5×11.
- 00:10:31 Ben may want the logo raised later; would pay 25–50% more, not 100%; Austin: "quite a jump when you do … that UV … on larger surface area pieces".
- 00:11:24 other products (yard signs for realtors etc.) — not used.

## Verified vs inferred
- VERIFIED: everything in the timeline; ordered spec; two proofs; production masks exist for front and back; shipped.
- INFERRED: that proof v1 left the phone number without raised UV (from Ben's request "Can you raise spot UV the phone number as well?"). Decision 7 states this plainly as our miss. The v1/v2 PDFs are in the private `proofs` bucket; Austin should confirm before publishing.
- INFERRED: exactly which elements carry UV on the back (the prose says "logo"; the macro image shows only the TACKETT GROUP wordmark raised). The masks are in private `production-files`.
- INFERRED: the dropped "coloured edges" were in the 08-04 first offer (Austin's own message says he dropped them; the visualizer auto-spec mentioned blue edge paint). Only current quote options survive in the DB.
- OUR RULE, not said on the call: "Spot UV won't cure on uncoated paper" and "emboss/deboss won't seat cleanly on laminate" — from locked production-rules. Used to explain why the raised folder would need laminated/coated stock. Austin on the call only said the price jumps on larger surfaces.

## Client online
- Ben Tackett — Broker Associate, Monument Realty; Fort Worth and North Texas; homes, land, farm & ranch; "Growing up on a farm gave me a working understanding of rural property" (tackettgroup.com). HAR.com: Monument Realty is "official real estate company of the Dallas Cowboys and Texas Rangers" (explains the star on his card back; not used in copy).
- One-line bio: Fort Worth broker associate with Monument Realty who sells homes, land and farm-and-ranch property across North Texas as Tackett Group Real Estate Advisors.
- `clientUrl` https://tackettgroup.com/ is live (HTTP 200) BUT the page currently shows builder placeholder text ("Drop hero image/video…", "Placeholder testimonials shown above"). Austin may prefer to omit `clientUrl` until the site is finished, or use https://monumentrealtytx.com/agent/ben-tackett.

## Risks / open questions for Austin
1. Consent: name, headshot and card artwork (client-artwork shows his face). Header comment carries the confirm line.
2. Third-party marks: his real card shows Monument Realty, a Cowboys-style star, Real Producers, Best of Zillow and Best of D badges. They appear only in `client-artwork` (his own artwork). Generated images deliberately avoid them (hero shows the wordmark only; the lower card blurs out). The folder simulations show only the Tackett Group lockup, although Ben asked for Monument's logo on the folder too.
3. Proof v1 phone-number miss is inferred — confirm or soften decision 7.
4. 20pt soft-touch has no paper registry row; studioRecipe uses `soft_touch_32pt` (the compared option) so the Studio launch carries a paper. `silk_matte_16pt` is tagged as the discussed alternative although weight wasn't discussed. Either could be dropped; or add a `soft_touch_20pt` registry row.
5. Folder upsell is open: raised-UV folder never priced. Worth a follow-up with Ben.
6. Private contact data: phone/email blurred in the board; no prices, vendors, tracking or tool names in copy. Headshot original has GPS EXIF — never uploaded.
7. Diagram `uv-layers` is illustrative (alt/caption say so) rather than "production simulation"; change wording if you want the literal house phrase.

## Images
11 final (see images.json). 13 generations, 26 credits (balance 600.97 → ~574.97). Rejected: 47fe03dd (hero r1: chrome-looking letters, rendered the star and partner marks), 193dee99 (hollow outlined letters, stone slab), 158a5fc1 (stack heights equal), raw 886e93ea (text labels — fixed locally and re-uploaded as e711cf20).

## Studio seed
Pick: `raised-uv-stack` (job f3f97fa5) — blank white soft-touch cards, black bars under a thick raised clear gloss coat, no client mark. Backup: `thickness`.

Starter brief: "A business card on 20pt white soft-touch: velvety, dead-matte, no sheen. Print it in full colour and add a raised clear gloss coat only on the few things someone should feel first: the logo on the back, the name and phone number on the front. Keep everything else flat so the raised parts stand out, and keep the design simple enough to stay affordable at 500 cards."

---

# Fact-check: Tackett Group / Ben Tackett (2026-09-29)

Sources checked: full transcript (`Ben Tackett - New Project - 2026_08_05 17_06`), DB (PP-2026-0522 order, proofs, all order_messages), tackettgroup.com (live, re-scraped with maxAge 0).

## Verified
- Upload + note on 08-04 ("I want 500… soft touch with raised spot UV. Thicker stock if possible"). Call 08-05. Revised quote the same afternoon: "I dropped the colored edges to bring the price into your budget", two folder options.
- Ordered 08-06 04:24 UTC (evening of the 5th in Texas): 500 × 20pt soft-touch, 4/4, raised spot UV F&B. The per-card price is below the figure Ben named, so "inside the budget he named" holds.
- Proof v1 08-10. Ben's reply 08-11: the line between Farm & Ranch and Luxury "should be straight", raise the phone number too. v2 approved about a minute after upload. Shipped 08-19 (13–14 days after ordering).
- Call lines: full colour because of the photo and colour logos; the spot-colour route otherwise; raised spot UV "popular… easy to do"; silk matte = premium electronics packaging; soft-touch "peach… rubbery"; 20pt vs double-thick "just so you can see the difference"; hi-res logo AI/EPS and original iPhone photo; folders (250 minimum, his logo + Monument's in black on white, natural/uncoated, two pockets, card holder right, 9×12). Raised UV on folders: "25 or 50% more… not 100%"; "quite a jump… on larger surface area pieces".
- Farm upbringing line: tackettgroup.com.

## Changes made to prompt.md
1. constraintLine: "a per-card price he named before the call ended" → "at the start of the call". He gave the number in the first minute.
2. "ran the photo through our restoration tools" → "worked from the original photo". On the call you said it *should* be run through restoration, but no record shows it was done. The decision 6 `chose` ("photo cleaned up" → "file repaired", which matches your "rebuild, repair" message) and the specItem got the same fix.
3. Decision 7 constraint: "a crooked divider" → "the divider wasn't straight and the phone number wasn't raised". Ben's words are "should be straight"; "crooked" read as sloppier than the record shows.
4. "Where it stands": "are still on his quote" → "were left open on his quote". That was true as of 08-06; the current state isn't checked.

## For Austin to decide
- **clientUrl**: tackettgroup.com still shows builder placeholder text today ("Drop hero image/video — aerial North Texas land…"). Linking to an unfinished site could embarrass Ben. Use his Monument Realty agent page or omit the field until his site is done.
- Consent: name, headshot and full card artwork (with Monument Realty, Best of Zillow, Real Producers and Best of D marks) in `client-artwork`.
- "Rebuilding the files" says Ben "had software swap Monument's logo in" (on the call he said AI did it). It's accurate and the tool isn't named, but it's a slightly unflattering detail about his own file. Keep it or cut to "the lockup had been patched from an older version".
- Proof v1 leaving the phone number flat is inferred from his request; the proof PDFs are private. Confirm.
- House-rule claims not said on the call: "Emboss/deboss don't seat cleanly on a laminated card", "Spot UV won't cure on uncoated paper" (decision 8, swap 0), and "soft-touch makes raised gloss look brighter than silk". They're consistent with production rules; keep them if you stand by them.
- A raised-UV folder was never priced. The copy says so. Possible follow-up with Ben.

## Redaction / voice
No prices (per-card figure and order total kept out), no vendor, no Apple, no AI tool names, no tracking number. Voice is plain, no filler found.
