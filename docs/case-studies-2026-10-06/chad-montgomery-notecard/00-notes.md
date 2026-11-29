# 00-notes: Chad Montgomery case study (PP-2026-0726), draft package

**Built:** 6 Oct 2026, Cowork subagent. **Status:** DRAFT, nothing sent to Lovable yet (main agent sends + logs). `publishedAt: null`, preview only.
**Files here:** `copy.md` (full copy, SEO, schema, alt text, llms line), `lovable-prompt.md` (ready-to-send prompt, rehost table included).
**Customer not contacted.** Do not contact him about the case study until his proof is approved.

## Publish gate (both required)
1. Chad approves proof v1 (or a later version). If he picks Gold instead of Antique Gold, or changes the paper, update "Where it stands", decision 6/7 wording and the hero/flat-lay renders before publishing.
2. Chad explicitly agrees to be featured (consent rule after the 2026-10-05 takedown). Record the consent (where, when, what he agreed to) here before flipping `publishedAt`.

## Consent questions for Austin / Chad
- **Name on the card.** Every render shows "CHAD MONTGOMERY". Keep it, or swap to a generic name (e.g. "A. MONTGOMERY" or a fictional name)? If swapped, the flats regenerate in one command (`src/layout.py` NAME constant, then `render.py`, `support.py`) and the four photo renders need regenerating from the new flat (~4-6 generations).
- **Client name on the page.** `clientName: "Chad Montgomery"`, first name throughout the prose. Alternative if he prefers privacy: "A private client" + first name only.
- **His mockup.** `client-mockup` shows his original AI mockup (contact band blurred, name visible). OK to show as "the starting point"?
- **Austin's penguin story.** Mentions an unnamed designer client and the penguin-on-pinstripe print. Fine as written (no name), Austin to confirm.
- **176-2M link.** The swatch lives on `/foil/chenhui/matte-gold-silver` (URL carries a vendor slug). Copy links `/foil` only. OK to link the collection page directly?

## Redaction done
- Contact line on every flat and render replaced with placeholder: `100 MAIN STREET, ANYTOWN CA 00000` / `[phone removed] | HELLO@EXAMPLE.COM`. Renders QA'd: placeholder reproduced, no real address/phone/email anywhere.
- His mockup's bottom contact band (it carried a business email/URL and phone) blurred.
- No town, county or region named in copy (removed "Northern California").
- No vendor names, costs, file naming, AI tool names (no image tool named), pricing methodology, delays or apology content.
- Only rasters go public: no SVG/PDF plates. The vector plate is a PNG board.

## Images (local: /home/claude/chad-cs/img/)
| role | local file | public source URL (for rehost) | notes |
|---|---|---|---|
| hero | hero.png | https://d8j0ntlcm91z4.cloudfront.net/user_351ha6yt89GsFn7MyJYDu9ug765/hf_20261006_020855_0a898c8e-6dba-47c6-86c6-667538caa534.png | 3/4 angle, antique gold, straight trimmed edges |
| foil-macro | foil-macro.png | https://d8j0ntlcm91z4.cloudfront.net/user_351ha6yt89GsFn7MyJYDu9ug765/hf_20261006_020724_048c237a-b8be-458c-89d0-9fbdfd710e09.png | raking-light macro; banner geometry slightly simplified by the generator, letters correct |
| flatlay | flatlay.png | https://d8j0ntlcm91z4.cloudfront.net/user_351ha6yt89GsFn7MyJYDu9ug765/hf_20261006_020728_5e9b0137-a9cd-4e66-8289-10b52057922a.png | card + blank envelope + typewriter keys at corner (key caps carry their own letters, nothing invented on the card) |
| gold-vs-antique | gold-vs-antique.png | https://d8j0ntlcm91z4.cloudfront.net/user_351ha6yt89GsFn7MyJYDu9ug765/hf_20261006_021130_801544f8-c08f-4894-af57-6000730c848b.png | bright gold left, antique right |
| client-mockup | client-mockup.png | https://d2ol7oe51mr4n9.cloudfront.net/user_351ha6yt89GsFn7MyJYDu9ug765/9e6b2ee4-47e1-4638-9c11-3c2256c6ec0f.png | his mockup, contact band blurred |
| vector-plate | vector-plate.png | https://d2ol7oe51mr4n9.cloudfront.net/user_351ha6yt89GsFn7MyJYDu9ug765/3ad18270-e49b-4283-8dd1-5ae55967e9c6.png | K100 plate board + detail, typing field dashed |
| wave-compare | wave-compare.png | https://d2ol7oe51mr4n9.cloudfront.net/user_351ha6yt89GsFn7MyJYDu9ug765/e31ebc8b-faff-46de-b148-0ce06c6c97d8.png | swap board: mockup crop vs rebuild |
| foil-compare-flat | foil-compare-flat.png | https://d2ol7oe51mr4n9.cloudfront.net/user_351ha6yt89GsFn7MyJYDu9ug765/79833213-260f-4b68-bd5e-668570774885.png | swap board: bright gold vs 176-2M (flat sim) |
| flat-antique | flat-antique-web.png (full res flat-antique.png, 2591×3353) | https://d2ol7oe51mr4n9.cloudfront.net/user_351ha6yt89GsFn7MyJYDu9ug765/d359621d-652c-4518-8c75-7bd204219c92.png | redacted flat, antique gold |
| (OG) | og-1200x630.png | https://d2ol7oe51mr4n9.cloudfront.net/user_351ha6yt89GsFn7MyJYDu9ug765/e5c4d1e4-98dd-4fe2-8d6a-e28b2759a166.png | clean hero crop; page default og from hero is fine |

Rejected renders kept in `img/renders/` (hero-v1 deckled edges; compare-v1 missing contact lines; compare-v2 squashed proportions; compare-v3 invented text). 9 generations used (budget 10). The generator reported the model as `nano_banana_2` although `nano_banana_pro` was requested.

## How the flats were made
Proof scripts (`claude/proofs/pp-2026-0726-chad/layout.py`, `geom.py`) re-run locally with the contact constants swapped for placeholders; the wave was composited from the proof v1 raster (the vectorised wave source file isn't in the project). Local copies: `/home/claude/chad-cs/src/` (`layout.py` NAME/C1/TEL/EM constants make a name swap a one-line change).

## Next steps
- Main agent: send `lovable-prompt.md` to Lovable, log it in `claude/command-center/lovable-send-log-2026-10-06.md`, check the reply (rehost aspect/well, 176-2M/notecards/unmappedTags answers).
- On proof approval + consent: Austin sets `publishedAt`; update "Where it stands"; consider real photos after print.
