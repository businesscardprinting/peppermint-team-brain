# Kismet case study extension: notes (2026-10-06)

Status: copy, renders and Lovable prompt ready. **Lovable prompt NOT sent**; the main agent sends and logs it.
Page: `/case-studies/kismet-vending-letterpress-cotton` (slug, URL, publishedAt 2026-09-28 unchanged).
Lovable project 29d6005c-819c-4a6e-8805-422ccd239572. Files touched by the prompt: Kismet entry in `src/data/case-studies/studies.ts` + `kismet` block in `src/data/case-studies/renders-2026-09.ts`.

## Sources
- K2: consultation 2026-10-05, Megan Shekleton + Jera Foster-Fell + Austin. Gemini notes + full 55:49 transcript, Drive 16NWUPrZaPBwqHmvUTf7zF8AKtEa7pcBFCBzSns84OH0. Read in full.
- `claude/estimating-dept/finish-curation.md` §0, §1.1, §3.1 (Kismet playbook).
- Existing Kismet entry (decisions 1–7, swaps 0–2, 14 renders) read from the repo.
- DB: one quote, QR-2026-1184 (megan@kismetvending.com, status quoted). `file_urls` is empty, so the render references are crops of the founders' concept boards already rehosted on the page (`concept-cards`, `concept-sleeves`).

## What the call decided (used in copy)
- Aligned: letterpress off the table for this run (cost, labour). Single sleeve die-cut shape.
- Proposed by Austin, being priced: premium uncoated pulp "hang-tag" paper instead of cotton (or single-ply 16pt cotton); spot-colour offset black as baseline (gunmetal Pantone black possible); thermography as the dimensional option; black hot foil + deboss in one hit (late addition, about the same as thermography); one deboss shape instead of five; folded/scored chipboard sleeve as an alternative to the constructed envelope.
- Deferred: final choice of options and finishing; founders to review revenue model, start from a "flat offset, no finish" baseline and add layers.
- Open homework (client): confirm the width/thickness limit (1.1 mm noted), flat dimensions and caliper of the folded sleeve, machine photos, machine-test coated vs uncoated sleeve material, brief their designer this week.
- Austin's homework: confirm thermography and foil-deboss pricing with the estimator; quote scenarios incl. folded sleeve; estimate tipping points for a co-branded "shell" programme.

## Kept OUT of the public page (firewall / discretion)
- The founders' target cost per card+sleeve and the budget frame discussed. No prices at all.
- Vendor/estimator names, production location, die metals sourcing, the fulfillment department.
- The co-branded shell programme and partner names (future business, not ours to publish).
- The ACL pop-up, Megan's personal remarks, Austin's profanity.
- Austin's "silk screen" slip for offset plates (finish-curation C12): copy says "plates".

## Renders (Higgsfield, nano_banana_pro requested; job metadata reports `nano_banana_2`)
8 generations total, 6 final, 2 rejected. House style: black honed stone plinth, pure black background, soft key upper left, shallow DOF. Cards are LANDSCAPE because the founders' own artwork is landscape (brief said portrait; following their art). Sleeve is portrait, as in their concept.

| role | what | local | source URL |
|---|---|---|---|
| foil-deboss | Semi-gloss black foil + deboss, four-point star card, uncoated off-white | /home/claude/kismet-cs/renders/foil-deboss.png | https://d8j0ntlcm91z4.cloudfront.net/user_351ha6yt89GsFn7MyJYDu9ug765/hf_20261006_020633_79389e5f-11c5-4694-a60c-a03afda095b0.png |
| thermography-dimples | Raised gloss ink with crater dimples, macro | /home/claude/kismet-cs/renders/thermography-dimples.png | https://d8j0ntlcm91z4.cloudfront.net/user_351ha6yt89GsFn7MyJYDu9ug765/hf_20261006_020434_6f716bb9-701d-4191-9712-bb4fbdb46eec.png |
| letterpress-pillow | Letterpress pillowing on double-thick cotton, edge visible | /home/claude/kismet-cs/renders/letterpress-pillow.png | https://d8j0ntlcm91z4.cloudfront.net/user_351ha6yt89GsFn7MyJYDu9ug765/hf_20261006_020435_83696cbc-2144-473b-851b-2172b8c7f060.png |
| offset-flat | Spot-colour offset black, flat, uncoated pulp (budget route) | /home/claude/kismet-cs/renders/offset-flat.png | https://d8j0ntlcm91z4.cloudfront.net/user_351ha6yt89GsFn7MyJYDu9ug765/hf_20261006_020434_4e7ff67a-43ad-43a7-8a36-131b2599301e.png |
| sleeve-one-shape | Oxblood sleeve, arch window framing the eight-point star | /home/claude/kismet-cs/renders/sleeve-one-shape.png | https://d8j0ntlcm91z4.cloudfront.net/user_351ha6yt89GsFn7MyJYDu9ug765/hf_20261006_020434_66ded8e5-4e50-4514-b31b-17517ac03713.png |
| sleeve-folded-vs-envelope | Folded white sleeve vs constructed arch-window envelope (16:9) | /home/claude/kismet-cs/renders/sleeve-folded-vs-envelope.png | https://d8j0ntlcm91z4.cloudfront.net/user_351ha6yt89GsFn7MyJYDu9ug765/hf_20261006_020633_6da87d56-6b3c-4b45-b088-1fd2c88afcc0.png |

Rejected: foil-deboss v1 `d70611dc` (wordmark garbled, read like letterpress, no foil sheen); sleeve-compare v1 `e9f710b0` (folded sleeve wrong construction, card fragments with partial text).
Reference media (Higgsfield): front-4pt `eb789295`, front-8pt `27c11326`, back `7da06094` (unused), sleeve-arch `91e65ed7`.

QA notes: letterpress, offset, foil v2 and sleeve wordmarks match the founders' face closely; thermography wordmark is a slightly wider flared serif than theirs (star-in-E kept) — acceptable as a technique macro, flag if Austin wants it redone. Folded sleeve is shown standing tent-style; real vending sleeves fold like a booklet; acceptable as "a visualization". Captions/swap text say "visualization of an option discussed, not the printed run".

## Uncertain / for Austin
1. Consent: the page already carries the founders' working art; the new renders reuse it. Same consent question as the original publish.
2. `thermography` technique id: not in `FINISH_TAGS`; the prompt asks Lovable to use it only if it resolves, else keep `raised-spot-uv` (which is technically wrong for this page).
3. `updatedAt` is typed "DB rows only"; prompt sets it only if code rows read it.
4. Outcome is still open (founders deciding, estimates due 6 Oct). Update "Where it stands" when they choose.

## Next step
Main agent: send `lovable-prompt.md`, log in `claude/command-center/lovable-send-log-2026-10-06.md`, verify the diff, then update this file.
