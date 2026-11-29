# Peppermint Pinterest Engine — Playbook v1 (2026-09-29)

## What's in the seed

104 pins, one fresh image each. Every image is an original portrait PNG from our case-study library, at 1536–1632 px wide and a 3:4 to 4:5 ratio. All images are already public in our Supabase storage, so nothing needed re-hosting. Each pin links to its own case study, with `utm_source=pinterest&utm_medium=social&utm_campaign=pin_seed_q4_2026&utm_content=<slug>` so GA4 attributes every visit. 100 case studies are represented. The five wedding pins beyond that use alternate images of the two wedding studies, spaced at least seven days apart, because Pinterest counts a new image as a fresh pin even when the URL repeats.

The schedule runs October 1–27: four slots a day at 13:00, 17:00, 21:00 and 01:00 UTC, which is US morning through US evening. Boards are interleaved, so the feed never shows three business cards in a row. The copy is written in house voice, passed through the banned-phrase checker, and contains no vendor names, prices or AI mentions. We didn't use `plastic-across-the-whole-range`: its images show wood, kraft and rag cards, not plastic. That's a site bug, covered in the Lovable prompt.

## Boards (auto-created by the CSV; paste these descriptions afterward)

**Luxury Business Card Design** — Thick, edge-painted, spot-gloss, die-cut and duplexed business cards. Every one has a real spec behind it: the stock, the weight, the finish and the reason it was chosen. Case studies from Print Peppermint, a specialty print studio in Berlin and the US.

**Foil Business Cards** — Hot foil stamping on cotton, black board and coloured stock: gold, copper, rose gold, silver, holographic and matte foils. Each card links to how it was made.

**Letterpress & Embossed Business Cards** — Letterpress, blind emboss and deboss on thick cotton. You can feel the impression under your thumb, and every card shows the build.

**Metal, Plastic, Wood & NFC Business Cards** — Stainless, brushed and coated steel, frosted plastic, eight wood species, and NFC tap cards. Covers where the antenna goes and what each material can and can't do.

**Wedding Invitations & Stationery Suites** — Letterpress and foil wedding invitations, save the dates, RSVPs and welcome cards. Modern wedding stationery on cotton, with painted edges, die cuts and none of it ivory by default.

**Stationery, Notecards & Letterhead** — Foil and letterpress notecards, thank-you cards, monogram stationery, letterhead and envelopes. Includes studio design studies plus client work.

**Packaging Design & Custom Boxes** — Rigid boxes, kraft mailers, cartons and presentation boxes with blind emboss, foil and one-colour letterpress. Packaging design case studies.

**Labels, Hang Tags & Product Packaging** — Bottle labels, hang tags, coffee pouches, wrapping paper and inserts. Product packaging design with specialty finishes.

**Hospitality & Brand Collateral Design** — Menus, coasters, belly bands, folders, red envelopes and hotel collateral. Print for restaurants, resorts and brands that hand things to guests.

## How to upload (desktop only)

1. Pinterest (business account) → Create → Create Pin → **Bulk create Pins** (or Settings → Bulk create Pins) → upload `peppermint-pins-week1.csv`.
2. Pinterest's own help pages say you can only have **10 Pins scheduled at a time** and schedule at most 30 days ahead. It's not clear whether the CSV tool obeys that cap. If week 1 imports cleanly with all 26 scheduled, upload weeks 2–4 the same way; the whole schedule sits inside 30 days if uploaded by October 1. If it rejects anything past 10, stop there. The daily autopilot below takes over, and nobody hand-uploads anything.
3. After the first upload, add the board descriptions above and set the board cover to the strongest pin.

## The autopilot loop

**Daily poster (requires Pinterest API via Composio).** A scheduled task runs once a day. It reads the master queue, posts that day's 3–4 pins through `PINTEREST_CREATE_PIN` with alt text and the AI-modified disclosure where applicable, and marks them done. This replaces the CSV entirely once the API is confirmed. If Composio's app turns out to be Trial-only, the options are getting our own app to Standard access or using the OneUp scheduler (also on Composio).

**Weekly creative batch (Mondays).** Produce 15–25 fresh pins for the following week from three sources. First, the ~200 unused alternate images already in the case-study library: macros, backs and stacks. Each one is a legitimate fresh pin to an existing URL. Second, new editorial pins generated in the stone-plinth house style: Nano Banana Pro for material-faithful re-shoots of real work, GPT Image 2 for concept exploration, and Recraft for vector marks and pattern studies. Third, wedding-season editorial from now to February, when US engagement and planning traffic peaks. Every generated pin goes to a real page (a case study, the Studio with a seed, a paper or foil page, or a wedding product page). None goes to the homepage.

**Weekly read (Sundays).** Pull top pins by outbound clicks and saves (`PINTEREST_GET_TOP_PINS`, `GET_ACCOUNT_ANALYTICS`) plus GA4 sessions by `utm_content`. The winners get two or three new image variants the next week, and the losers' boards get less volume. The read gets a one-page summary in the project.

**Guardrails.** At most 5 fresh pins a day. No image reposted to more than one board inside a week. Nothing that imitates a client's work as if they commissioned something they didn't. Spec and design studies are labelled as studies. Pinterest's classifier auto-labels AI-made or AI-touched images as "Gen AI", and viewers can choose to see less of that content. So real photography and faithful re-shoots of shipped work lead, and pure concept images are a minority.

## Ads (after the tag is live and ~3 weeks of organic data)

Promote the top 3–5 organic pins, not new creative. Start with one consideration (traffic) campaign in two ad groups, wedding stationery and luxury business cards, targeting the US first, then the UK and DACH. Test at roughly €20–30 a day, about a quarter of the Google budget. Switch to a conversions objective (lead/checkout) once the Pinterest tag has recorded around 50 events. Pinterest is a discovery channel, so judge it on cost per quote request and assisted conversions, not last-click ROAS against Google Search.

## Later: Instagram, Etsy, video

Every pin image can also go to Instagram at 4:5. It's the same asset with a different caption register. Video (Reels, TikTok, Shorts) is where the Higgsfield motion tools come in: 6–10 second turntable and macro-light passes over the plinth shots. Build that after Pinterest has two weeks of data. Etsy only makes sense as an automated catalog of fixed-spec products (sample packs, notecard sets, a few wedding suites). It's a separate project, and Etsy requires production partners to be disclosed.
