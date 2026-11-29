# Peppermint Studio — Type Library v1

*Researched 3 Oct 2026. Licence terms were checked against live foundry pages on that date (see Sources). This is a working document, not legal advice.*

---

## 0. Read this first: three findings that change the plan

1. **Fontshare is no longer safe for Studio.** The ITF Free Font License **v2.0, dated 17 Aug 2026**, still allows free commercial use. But §02 now bans making the fonts available "through any website, application, online service, SaaS platform, design tool, template editor … as a selectable font for third-party users to create, edit, customize or generate their own content". Peppermint Studio does exactly that. Satoshi, General Sans, Clash Display, Cabinet Grotesk, Zodiak, Erode, Gambetta, Sentient, Boska, Tanker, Ranade, Switzer and the other ITF "Closed Source" faces are therefore **parked**: we can use them for our own website and brand, but not in the Studio, unless ITF grants a custom licence. The OFL fonts that Fontshare re-hosts (Space Grotesk, Archivo, Familjen Grotesk and others) are fine.
[line removed: personal]
3. **The 0.6 mm house minimum for foil means foil is for hero type only.** At small-text sizes (1.8–2.5 mm cap height), no normal text weight has 0.6 mm strokes. Even a Bold sans stem at 2.5 mm cap measures about 0.5 mm. Small text goes in **ink or letterpress**. Small foil is possible only in Black/ExtraBold low-contrast faces at 2.5 mm cap or more. A Didone in foil works only at monogram scale (about 20 mm cap or more).

**So the launch library is OFL-only: 70 free faces you can ship today with zero licence risk.** It is backed by 20 paid "hero" faces, which go live one at a time as platform licences are signed.

---

## 1. Conventions used in this document

- **Cap height to points:** for most faces cap height ≈ 0.70 em, so **pt ≈ 4 × cap-mm**. Examples: 2 mm cap ≈ 8 pt, 2.5 mm ≈ 10 pt, 8 mm ≈ 32 pt, 20 mm ≈ 80 pt. Scripts are measured on the capital's height, swash excluded.
- **Card** = 3.5 × 2 in = 88.9 × 50.8 mm, with a 3 mm safe margin, so the live area is about 83 × 45 mm. **Invite** = 5 × 7 in = 127 × 178 mm, with a 5 mm safe margin.
- **Foil/deboss code** (house rule: 0.6 mm minimum stroke for hot foil and for blind deboss):
  - `S✓` small-text foil is possible at cap ≥ 2.5 mm, but only in the named heavy weight.
  - `H≥n` hero foil/deboss is OK when the cap height is at least *n* mm in the named weight or optical size.
  - `INK` don't foil or deboss this face at any card size; print it in ink or letterpress instead.
  - These thresholds are **estimates** from contrast class (thinnest stroke as a fraction of cap height). Rough ratios: Black sans ≈ 0.22, Regular sans ≈ 0.12, text serif hairline ≈ 0.05, Didone hairline ≈ 0.02, copperplate ≈ 0.015. The renderer must verify every job (see §5, the erosion test).
- **B/F** = Backbone (timeless, neutral) or Fresh (current, taste-signalling; may date later).
- **Uses:** C = card, W = wedding/invite, B = box/packaging, T = hang tag/label.
- **Licence:** `OFL` = SIL Open Font License, OK for print, web, in-app selection and server rendering. `COM` = commercial; desktop/web prices shown, and Studio use needs a platform quote. `FFL` = Fontshare ITF FFL v2.0: no in-app use.

### Ban list (the director must never pick these)
Montserrat, Playfair Display / Playfair, Lato, Poppins, Raleway, Open Sans, Roboto, Bebas Neue, Lobster, Pacifico, Great Vibes, Alex Brush, Allura, Parisienne, Sacramento, Dancing Script, Tangerine, Italianno, Cinzel (allowed only if the brief literally says "Roman"), Cormorant Garamond (overexposed in the wedding/AI aesthetic; use EB Garamond or Ysabeau), Satoshi in Studio (FFL-restricted, and the 2022–24 startup default).

---

## 2. The category system (16 categories)

The director picks a category first and a face second. Image prompts use the **prompt phrase**, never a font name: image models can't reproduce real fonts, and production artwork is always re-typeset with the real font files, as the house rule already requires.

| Code | Category | When to use | Mood words | Finishes it suits | Image-prompt phrase |
|---|---|---|---|---|---|
| DID | Didone / high-contrast serif | Fashion, luxury, black-tie, beauty, fragrance boxes | couture, crisp, haughty, editorial | Large foil monograms (≥20 mm cap), letterpress ink, edge-painted cards; never small foil or deboss | "high-contrast Didone serif, hairline serifs, vertical stress, fashion-masthead" |
| EDS | Editorial / soft display serif | The "fresh serif" default for creative pros, modern weddings, restaurants | warm, literary, sensual, current | Foil in Bold/Black display cuts; deboss on cotton; duplex | "contemporary soft display serif, ball terminals, gentle wedge, editorial" |
| TOS | Transitional / old-style text serif | Law, finance, publishing, heritage, invitation body text | trustworthy, bookish, calm, timeless | Letterpress ink (best match); foil only for hero names | "classic old-style book serif, Garamond/Caslon feel, letterpress bite" |
| WDG | Wedge / glyphic serif | Architects, galleries, Nordic brands, sharp-edged luxury | chiselled, precise, cool, intellectual | Blind deboss (serifs read as cuts), foil at medium sizes | "wedge-serif with triangular chiselled serifs, carved precision" |
| SLB | Slab serif | Bakeries, hardware, crafts, kids, Western, breweries | sturdy, honest, friendly, Americana | **The best foil and deboss category** (low contrast); thick stock, edge paint | "Clarendon/slab serif, bracketed heavy serifs, vintage shop sign" |
| NGR | Neo-grotesk | Architecture, consultancies, tech, all supporting text | neutral, Swiss, quiet, competent | Small text in ink; Medium+ for foil heroes; perfect for backs of cards | "neutral Swiss neo-grotesk sans, tight spacing, modernist" |
| GEO | Geometric sans | Design-forward brands, kids, wellness, real estate | confident, clean, optimistic, Bauhaus | Foil (round strokes hold well); deboss in Medium+ | "geometric sans, circular O, Bauhaus/Futura structure" |
| HUM | Humanist sans | Healthcare, therapy, education, NGOs, invite small print next to serifs | open, kind, legible, human | Ink small text; foil Semibold heroes | "humanist sans with calligraphic stroke modulation, open apertures" |
| NWD | Grotesk-with-quirks / new wave display | Agencies, fashion streetwear, coffee, music, merch tags | opinionated, playful, Gen-Z-literate, ink-trap | Foil in Bold+, die-cut tags, thick colour-core stock | "quirky contemporary grotesk with ink traps and odd terminals, poster display" |
| FLR | Flared / inscriptional | Spa, jewellery, wineries, ceramics, monograms, timeless weddings | carved, classical, serene, mineral | **Excellent for blind deboss** (flares read like stone-cut); foil caps | "flared inscriptional capitals, Optima/Trajan stone-carved feel" |
| FSC | Formal script / copperplate | Formal weddings, names only (never paragraphs) | romantic, ceremonial, hand-engrossed | Letterpress ink or digital; foil only at ≥20–30 mm cap; never deboss | "pointed-pen copperplate script, fine hairlines, swash capitals" |
| CBS | Casual / brush script | Bakeries, cafés, kids, gig posters, merch | spontaneous, warm, energetic | Foil OK (thick strokes) if no dry-brush texture; ink for textured | "loose brush-lettered script, confident gestural strokes" |
| MLS | Monoline script | Retro diners, signage, casual weddings, shop marks | breezy, vintage, signwriter | Foil only in heavier monolines; thin monolines in ink | "monoline retro script, even stroke weight, 1950s signwriting" |
| BLK | Blackletter | Rock-and-roll weddings, tattoo, breweries, German heritage, metal | gothic, rebellious, ancestral | Foil in Bold (dense black shapes foil beautifully); deboss Bold | "textura/fraktur blackletter, broken strokes, gothic" |
| MON | Monospace | Supporting details, tech, labs, record labels, "spec sheet" aesthetics | systematic, deadpan, nerd-chic | Ink; foil only Medium+ at heroes | "monospaced typewriter/code font, equal-width characters" |
| STN | Stencil / experimental | Breweries, crates, streetwear, packaging, statement tags | industrial, utilitarian, bold | Foil and deboss in Bold (the bridges are thick); die-cut | "industrial stencil letters with bridges, crate-stamp" |

**Director rules:** use at most 2 families plus 1 accent. A script is always paired with a sans or serif text face. FSC/MLS are used for names and headlines only. For any brief that wants foil or deboss on small text, push the small text into ink and say why in one sentence.

---

## 3. The library (90 faces + 13 parked Fontshare faces)

### 3a. Main library (70 OFL + 20 paid heroes)

| # | Name | Foundry / source | Cat | B/F | Mood | Uses | Foil/deboss (0.6 mm) | Licence · where · price | Pair with |
|---|---|---|---|---|---|---|---|---|---|
| 1 | Bodoni Moda | Owen Earl · Google Fonts | DID | B | couture, crisp | C W B | Black, opsz 96: H≥20; otherwise INK | OFL · fonts.google.com · free | Inter Tight, Ysabeau |
| 2 | Libre Bodoni | Impallari/Fuenzalida · GF | DID | B | classic editorial, sturdier Bodoni | C W | Bold H≥14 | OFL · GF · free | Hanken Grotesk |
| 3 | Kalnia | Frida Medrano · GF (2023) | DID | F | theatrical, wide, Belle Époque | W B T | Bold/wide H≥16; Thin INK | OFL · GF · free | Hanken, DM Mono |
| 4 | Gloock | Duarte Pinto · GF (2023) | DID | F | sharp, sultry, wedge-tipped | C W | single weight, H≥14 | OFL · GF · free | Instrument Sans, DM Mono |
| 5 | Coconat | Collletttivo | DID | F | Italian, playful high-contrast | C B | Bold H≥16 | OFL · collletttivo.it · free | Apfel Grotezk |
| 6 | **Domaine Display** | Klim | DID | B | refined luxury, razor serifs | W B | Bold/Black H≥16; Light INK | COM · klim.co.nz · ~US$60+/style desktop; web/app exclude end-user customisation → bespoke quote | Söhne |
| 7 | **SangBleu** (Kingdom/Sunrise) | Swiss Typefaces | DID | F | sharp, fashion, tattoo-classical | C B | Bold H≥14 | COM · swisstypefaces.com · listed 400 CHF/45 styles (all-inclusive licence, ≤25 staff); confirm platform use | Söhne, Inter Tight |
| 8 | Fraunces | Undercase · GF | EDS | B* | warm, wonky, bookish | C W B T | opsz 144 Black, SOFT 100: H≥8 | OFL · GF · free | Instrument Sans, DM Mono |
| 9 | Instrument Serif | Instrument · GF (2023) | EDS | F | condensed, cool, editorial | C W | Regular only, fine hairlines: H≥16; small INK | OFL · GF · free | Instrument Sans, Fragment Mono |
| 10 | Young Serif | Bastien Sozeau · GF (2023) | EDS | F | heavy, friendly, vintage-modern | C B T | low contrast: H≥5, near-S✓ ≥3 | OFL · GF · free | Hanken Grotesk |
| 11 | DM Serif Display | Colophon · GF | EDS | B | punchy, generous | C B | H≥12 | OFL · GF · free | DM Mono, Inter Tight |
| 12 | Mazius Display | Collletttivo | EDS | F | extra-contrast, art-school ligatures | W B | H≥20 | OFL · collletttivo.it · free | Apfel Grotezk |
| 13 | Basteleur | Keussel · Velvetyne | EDS | F | carved, medieval-punk, natural wine | C T | Bold H≥10; Moonlight INK | OFL · velvetyne.fr · free (Velvetyne asks for credit) | Fragment Mono |
| 14 | Libre Caslon Condensed | Impallari et al. · GF (added 28 Sep 2026) | EDS | F | narrow colonial-editorial | W C | Bold H≥12 | OFL · GF · free | Libre Caslon Text, Inter Tight |
| 15 | **Canela** | Commercial Type | EDS | F | soft-tipped, sensual, fashion | W C B | Bold/Black H≥10; Thin INK | COM · commercialtype.com · from US$50/style, $325/family, $800 collection; server/PDF use → "contact us" | Söhne, Inter Tight |
| 16 | **Ogg** | Sharp Type | EDS | F | calligraphic, rich, gallery | W B | Bold H≥12 | COM · sharptype.co · styles from US$50, family from $350; single-brand desktop EULA | PP Neue Montreal |
| 17 | **PP Editorial New** | Pangram Pangram | EDS | F (saturated 2019–24) | narrow, 90s editorial | C W | Bold H≥12; Thin INK | COM · pangrampangram.com · trial = personal only; full-family tiers from US$480 per licence type (print 1 seat / web 10k pv / app 10k MAU); company licences renew yearly | PP Neue Montreal |
| 18 | **Reckless** | Displaay | EDS | F | 70s, sultry, ink-trap | C W B | Medium+ H≥10 | COM · displaay.net · from €55/style | Söhne, Hanken |
| 19 | **GT Super** | Grilli Type | EDS | F | 70s–80s display, expressive | W B | Display Bold H≥12 | COM · grillitype.com · check price (Grilli families run hundreds of US$) | Söhne, Inter Tight |
| 20 | **Ohno Blazeface** | OH no Type Co. | EDS | F | fat, cheeky, rock-and-roll | C T B | 72pt optical cut H≥6 (fat strokes) | COM · ohnotype.co · Italic family US$99 (desktop 1–3 users) | Vulf Mono |
| 21 | EB Garamond | Duffner/Pardo · GF | TOS | B | literary, gentle | W C | Bold H≥12; text INK | OFL · GF · free | Ysabeau |
| 22 | Libre Caslon Text | Impallari · GF | TOS | B | colonial, trustworthy | C W | Bold H≥10 | OFL · GF · free | Inter Tight, Libre Caslon Display |
| 23 | Newsreader | Production Type · GF | TOS | B | editorial, calm, has opsz | C W | opsz 72 Bold H≥10; use opsz 6–14 for small ink | OFL · GF · free | Schibsted Grotesk, Hanken |
| 24 | Source Serif 4 | Frank Grießhammer · GF | TOS | B | sober, legal, opsz | C | Semibold opsz 60 H≥9 | OFL · GF · free | Inter Tight |
| 25 | Baskervville | ANRT · GF | TOS | B | English, academic | W C | Bold H≥12 | OFL · GF · free | Hanken Grotesk |
| 26 | Sorts Mill Goudy | League of Moveable Type · GF | TOS | B | antique, bookplate | W T | H≥12 | OFL · theleagueofmoveabletype.com · free | League Spartan |
| 27 | **Signifier** | Klim | TOS | F | brutalist 17th-c., intellectual | C | Black H≥8; Regular H≥12 | COM · klim.co.nz · from ~US$60/style; App/Web exclude end-user customisation → bespoke | Söhne |
| 28 | **GT Alpina** | Grilli Type | TOS | F | workhorse with flair; Condensed/Fine widths | C W B | Medium H≥10; Fine INK | COM · grillitype.com · full family (70 styles) US$945 base licence | Söhne |
| 29 | **Sainte Colombe** | Production Type | TOS | B | French, luminous, literary luxury | W C | Bold H≥12; Light INK | COM · productiontype.com · 10-style bundle €390 | Ysabeau, Inter Tight |
| 30 | **Value Serif** | Colophon (sold via MyFonts) | TOS | B | sturdy, friendly, low-key | C T | Bold H≥7 | COM · MyFonts · US$60/style, $288/6-style family | Hanken Grotesk |
| 31 | Hedvig Letters Serif | Kanon Foundry · GF (2023) | WDG | F | crisp, Nordic, slightly wedged | C | opsz 24 H≥10 | OFL · GF · free | Familjen Grotesk |
| 32 | Bagnard | Sébastien Sanfilippo · GitHub / Uncut | WDG | F | Napoleonic graffiti, wedge | C T | H≥8 | OFL (check OFL.txt in repo) · github.com/sebsan/Bagnard · free | DM Mono |
| 33 | **GT Sectra** | Grilli Type | WDG | F | calligraphic scalpel cuts | C B | Display Medium H≥12 | COM · grillitype.com · check price | Söhne, LL Brown |
| 34 | Zilla Slab | Typotheque · GF | SLB | B | sturdy, tech-warm | C T B | Bold H≥4; S✓ only in Bold ≥3 | OFL · GF · free | Inter Tight |
| 35 | Besley | Owen Earl · GF | SLB | B | Clarendon, Victorian shopfront | C T B | Black H≥3.5, S✓ ≥2.8 | OFL · GF · free | League Gothic, Hanken |
| 36 | Chunk Five | League of Moveable Type | SLB | B | poster, Western, hardware | T B | ultra-heavy H≥3, S✓ | OFL · theleagueofmoveabletype.com · free | League Gothic |
| 37 | Inter Tight | Rasmus Andersson · GF | NGR | B | neutral, Swiss, invisible | all | SemiBold H≥4; Black S✓ ≥2.5 | OFL · GF · free | any serif |
| 38 | Hanken Grotesk | Hanken Design · GF | NGR | B | friendly neutral | all | Medium H≥4.5; Black S✓ ≥2.5 | OFL · GF · free | Young Serif, Fraunces |
| 39 | Schibsted Grotesk | Bakken & Bæck · GF | NGR | B | Nordic editorial | C | Bold H≥4 | OFL · GF · free | Newsreader |
| 40 | Geist | Vercel · GF (2024) | NGR | B | tech-clean | C | Semibold H≥4 | OFL · GF · free | Instrument Serif, Geist Mono |
| 41 | Instrument Sans | Instrument · GF (2023) | NGR | F | crisp; width axis | C W | Medium H≥4.5 | OFL · GF · free | Instrument Serif, Gloock |
| 42 | League Gothic | League of Moveable Type · GF | NGR | B | condensed poster, Americana | T B | H≥4 | OFL · GF / theleagueofmoveabletype.com · free | Besley, Chunk Five |
| 43 | **Söhne** | Klim | NGR | B | Akzidenz memory, premium neutral | C B | Kräftig H≥4; Buch H≥5 | COM · klim.co.nz · family desktop ~US$400–700 (5 users; verify); App/Web exclude end-user customisation | Signifier, Domaine, Canela |
| 44 | **PP Neue Montreal** | Pangram Pangram | NGR | B | design-studio grotesk | C T | Medium H≥4.5 | COM · Pangram · same tier table as #17; yearly renewal for companies | Editorial New, Ogg |
| 45 | League Spartan | League of Moveable Type · GF | GEO | B | Futura-like, confident | C T B | Bold H≥3.5; Black S✓ | OFL · GF · free | Sorts Mill Goudy |
| 46 | Unbounded | NaN · GF | GEO | F | wide, techno, playful | T B | Bold H≥3.5; Black S✓ | OFL · GF · free | Fragment Mono |
| 47 | Albert Sans | Andreas Rasmussen · GF | GEO | B | Scandinavian geometric | C | Medium H≥4.5 | OFL · GF · free | Young Serif |
| 48 | **LL Brown** | Lineto | GEO | B | 1930s Swiss geometric, deadpan | C B | Bold H≥3.5; Regular H≥5 | COM · lineto.com · price on site; ask about app/server | GT Sectra, Sainte Colombe |
| 49 | Ysabeau | Christian Thalmann · GF (2023) | HUM | F | Garamond-skeleton sans, graceful | W C | Semibold H≥5 | OFL · GF · free | EB Garamond, Bodoni Moda, Ballet |
| 50 | Atkinson Hyperlegible Next | Braille Institute · GF (2025) | HUM | B | clear, civic, accessible | C | Medium H≥4.5 | OFL · GF · free | Source Serif 4 |
| 51 | Fira Sans | Mozilla/Carrois · GF | HUM | B | open, technical | C | Medium H≥4.5 | OFL · GF · free | Spectral, Newsreader |
| 52 | Bricolage Grotesque | Mathieu Triay · GF (2023) | NWD | F | ink-trapped, opinionated, opsz | C T B | ExtraBold opsz 96 H≥3, S✓ | OFL · GF · free | Newsreader, DM Mono |
| 53 | Syne | Bonjour Monde · GF | NWD | F | art-gallery, stretched ExtraBold | C T | ExtraBold H≥3.5; Regular H≥5 | OFL · GF · free | Newsreader |
| 54 | Familjen Grotesk | Familjen STHLM · GF | NWD | F | Swedish ad-agency quirk | C | Bold H≥4 | OFL · GF · free | Hedvig Letters Serif |
| 55 | Apfel Grotezk | Collletttivo | NWD | F | funky rounded-quirk grotesk | C T | Fett H≥3.5 | OFL · collletttivo.it · free | Mazius Display, Coconat |
| 56 | Funnel Display | NORD ID · GF (2024) | NWD | F | ink-trap, clipped corners | T B | Bold H≥3.5 | OFL · GF · free | Inter Tight |
| 57 | Big Shoulders | Patric King · GF | NWD | B | Chicago condensed industrial | T B | Bold H≥4 | OFL · GF · free | Besley |
| 58 | Karrik | Morizot/Le Bihan · Velvetyne | NWD | F | sharp quirky grotesk | C | Regular H≥5 | OFL · velvetyne.fr (credit) · free | Basteleur, Fragment Mono |
| 59 | Le Murmure | Jérémy Landes · Velvetyne | NWD | F | sharp condensed fashion display | B T | H≥8 (fine joins) | OFL · velvetyne.fr (credit) · free | Inter Tight |
[line removed: personal]
| 61 | **PP Right Grotesk** | Pangram Pangram | NWD | F | variable widths, poster punch | B T | Bold H≥3.5 | COM · Pangram · tiers as #17 | PP Editorial New |
| 62 | Marcellus | Astigmatic · GF | FLR | B | Roman, carved, spa | W C | H≥8; deboss-friendly | OFL · GF · free | Ysabeau |
| 63 | Forum | Denis Masharov · GF | FLR | B | antique Roman, temple | W | H≥10 | OFL · GF · free | EB Garamond |
| 64 | Belleza | Eduardo Tunni · GF | FLR | B | Optima-ish beauty-brand sans | C | H≥6 | OFL · GF · free | Bodoni Moda |
| 65 | Faculty Glyphic | Koto · GF (2024) | FLR | F | glyphic sans, chiselled | C T | H≥5 | OFL · GF · free | Newsreader |
| 66 | Messapia | Collletttivo | FLR | F | archaic inscriptional sans | C B | H≥5 | OFL · collletttivo.it · free | Coconat |
| 67 | Aboreto | Dominik Jáger · GF (2022) | FLR | F | wide inscriptional caps, jewellery | C B | caps only, H≥6 | OFL · GF · free | Gloock, Ysabeau |
[line removed: personal]
| 69 | Pinyon Script | Nicole Fally · GF | FSC | B | copperplate, classic | W | INK (hairlines ≈0.3 mm even at 20 mm cap) | OFL · GF · free | Bodoni Moda caps, EB Garamond |
| 70 | Petit Formal Script | Impallari · GF | FSC | B | legible, upright formal | W | H≥18 (sturdier hairlines) | OFL · GF · free | Libre Caslon Text |
| 71 | Monsieur La Doulaise | Sudtipos · GF | FSC | F | flamboyant, ornate | W | INK | OFL · GF · free | Forum, Marcellus |
| 72 | Ballet | Omnibus-Type · GF | FSC | F | pointy, high-contrast, opsz | W | opsz 16 cut H≥20; else INK | OFL · GF · free | Ysabeau |
| 73 | Caveat Brush | Impallari · GF | CBS | B | handwritten, warm | T C | H≥6 | OFL · GF · free | Hanken Grotesk |
| 74 | Nanum Brush Script | Sandoll · GF | CBS | F | quick, gestural | T | H≥8 (dry ends) | OFL · GF · free | Inter Tight |
| 75 | Sedgwick Ave Display | Vergani/Burke · GF | CBS | F | NYC graffiti tag | T | H≥6 | OFL · GF · free | Big Shoulders |
| 76 | League Script | Haley Fiege · League / GF | MLS | B | swirly vintage monoline | W | thin monoline H≥15 | OFL · GF · free | League Gothic |
| 77 | Playwrite US Trad | TypeTogether · GF (2024) | MLS | F | schoolbook cursive, honest | W T | H≥10 | OFL · GF · free | Hanken Grotesk |
| 78 | Yesteryear | Astigmatic · GF | MLS | B | 1940s diner/bakery | C T B | H≥6 | OFL · GF · free | Besley, Young Serif |
| 79 | UnifrakturMaguntia | j. "mach" wust · GF | BLK | B | fraktur, German heritage | T | H≥8 | OFL · GF · free | IBM Plex Mono |
| 80 | Grenze Gotisch | Omnibus-Type · GF | BLK | F | variable blackletter, tattoo→tabloid | C T B | Bold/Black H≥5 | OFL · GF · free | Inter Tight, DM Mono |
| 81 | Texturina | Omnibus-Type · GF | BLK | B | textura, liturgical; opsz | W T | Bold H≥8 | OFL · GF · free | EB Garamond |
| 82 | Pirata One | Fuenzalida/Massi · GF | BLK | F | condensed gothic, rock | T | H≥6 | OFL · GF · free | Big Shoulders, IBM Plex Mono |
| 83 | IBM Plex Mono | Bold Monday · GF | MON | B | engineered | C T | Medium H≥4.5 | OFL · GF · free | Plex Sans/Serif, Grenze |
| 84 | DM Mono | Colophon · GF | MON | B | warm soft mono | C T | Medium H≥4.5 | OFL · GF · free | DM Serif Display, Gloock |
| 85 | Fragment Mono | Wei Huang/URW · GF | MON | F | Helvetica-as-mono, cool | C | H≥5 | OFL · GF · free | Instrument Serif, Basteleur |
| 86 | Necto Mono | Collletttivo | MON | F | quirky contemporary mono | C T | H≥5 | OFL · collletttivo.it · free | Mazius Display |
| 87 | **Vulf Mono** | OH no Type Co. | MON | F | typewriter italics, cheeky | C T | H≥5 | COM · ohnotype.co · check price (OH no families ~US$99+) | Ohno Blazeface |
| 88 | Big Shoulders Stencil | Patric King · GF (2025) | STN | F | industrial, Chicago | B T | Bold H≥4 | OFL · GF · free | Besley |
| 89 | Stardos Stencil | Vernon Adams · GF | STN | B | military crate | B T | Bold H≥5 | OFL · GF · free | IBM Plex Mono |
| 90 | Saira Stencil | Omnibus-Type · GF (2026) | STN | F | variable stencil, sporty | B | H≥4 | OFL · GF · free | Inter Tight |

\* Fraunces was the fresh pick of 2021–23 and is now close to a default. Keep it, but use `SOFT 100, WONK 0` and the high-opsz Black so it doesn't look like everyone else's.

**Freshness watch (my judgement):** Instrument Serif, Editorial New, Syne and Fraunces are getting saturated in 2025–26 web design. The library still uses them, but the director should rotate them with less-seen picks: Kalnia, Gloock, Coconat, Mazius, Hedvig Letters, Faculty Glyphic, Libre Caslon Condensed, Apfel Grotezk, Basteleur.

### 3b. Parked: Fontshare ITF faces (FFL v2.0, no in-app use)

These are good faces, legal for printpeppermint.com's own pages and for our own branding, but **not** as selectable or AI-chosen fonts in Studio. To use any of them in Studio, request a custom licence from ITF.

| Name | Cat | B/F | Mood | Foil | Studio-safe OFL substitute |
|---|---|---|---|---|---|
| Satoshi | GEO | (overused) | startup-clean | Bold H≥4 | Albert Sans / Hanken |
| General Sans | NGR | B | neutral | Semibold H≥4 | Inter Tight |
| Switzer | NGR | B | Swiss neutral | H≥4.5 | Inter Tight |
| Clash Display | NWD | F | sharp, crypto-era | Bold H≥4 | Funnel Display / Syne |
| Cabinet Grotesk | NWD | F | quirky grotesk | Extrabold H≥3.5 | Bricolage Grotesque |
| Tanker | NWD | F | heavy poster | H≥3 S✓ | Big Shoulders Black / Chunk Five |
| Ranade | HUM | F | soft humanist | H≥5 | Ysabeau |
| Zodiak | DID | F | variable high-contrast | Bold H≥16 | Bodoni Moda / Kalnia |
| Boska | DID | F | sharp italic-forward | Bold H≥16 | Gloock |
| Erode | EDS | F | soft serif | Bold H≥10 | Fraunces |
| Gambetta | TOS | F | contemporary text | Bold H≥10 | Newsreader |
| Sentient | TOS | F | grounded text serif | Bold H≥10 | Source Serif 4 |
| Gambarino | EDS | F | single-weight display | H≥12 | Instrument Serif |

---

## 4. Pairing recipes (25)

Sizes are **cap heights in mm** (pt ≈ 4 × mm). "Details" means phone, email, address and URL. Caps-set text is tracked +60 to +100 (thousandths of an em). Paid heroes always show a free OFL substitute so Studio can ship today.

| # | Brief | Hero (paid → free sub) | Text face | Card 3.5×2 in | Invite 5×7 in | Finish note |
|---|---|---|---|---|---|---|
| 1 | Rock-and-roll wedding | Ohno Blazeface → **Grenze Gotisch Black** | DM Mono | Monogram 12 · names 3.2 · details 1.9 | Names 18 (BLK) · "&" in Pinyon 14 · body 2.4 mono · RSVP 2.0 | Gold-foil the blackletter names on bone cotton; details in black letterpress. Avoid black stock here: "white" on dark is pigment foil, so small details would break the 0.6 mm rule |
| 2 | Quiet architecture practice | Söhne → **Inter Tight Medium** | Fragment Mono | Wordmark 4 (caps, +120) · name 2.6 · details 1.8 mono | Announcement: headline 6 · body 2.3 · details 1.9 | Blind deboss the wordmark (≥4 mm Medium ✓) on 48pt cotton; everything else letterpress ink |
| 3 | Bakery | — → **Young Serif** | Hanken Grotesk | Wordmark 9 · tagline in Yesteryear 5 · details 2.0 | Menu/flyer: title 14 · items 2.6 · prices 2.6 tabular | Young Serif is the foil star: gold foil wordmark on kraft; a Yesteryear tagline ≥6 mm can also foil |
| 4 | Law firm | Sainte Colombe → **Libre Caslon Display** caps | Source Serif 4 | Firm name 4.5 caps · partner 3.0 · title 2.0 small caps · details 1.9 | Event invite: firm 6 caps · body 2.4 · details 2.0 | Blind deboss only if the name is ≥10 mm; otherwise one-colour letterpress (safest) |
| 5 | Fashion label | Domaine Display / SangBleu → **Bodoni Moda** (opsz 96) | Inter Tight | Logotype 10 · name 2.4 caps · details 1.8 | Show invite: brand 22 · body 2.2 · details 1.9 caps | Foil the logotype only at ≥20 mm (back of card, oversized); otherwise black-on-black ink plus edge paint |
| 6 | Landscaper | — → **Besley Black** | Hanken Grotesk | Wordmark 7 · name 3.0 · details 2.0 | Seasonal card: headline 12 · body 2.6 | Besley Black small-foil OK at ≥2.8 mm; green foil on natural cotton |
| 7 | Black-tie wedding | — → **Pinyon Script** (names) | EB Garamond + Bodoni Moda caps | n/a | Names 16 (script caps) · "together with their families" 2.3 italic · date line 3.0 caps · venue 2.4 · RSVP 2.0 | Script in letterpress ink (hairlines fail foil); foil the Bodoni monogram at ≥20 mm on the envelope flap |
| 8 | Modern minimalist wedding | — → **Instrument Serif** | Instrument Sans | Save-the-date card: names 8 · date 3.0 · details 1.9 | Names 20 · body 2.4 · details 2.0 caps | Foil names at ≥16 mm; everything else blind or ink |
| 9 | Garden / boho wedding | — → **Ballet** (opsz 16) | Ysabeau | n/a | Names 18 · body 2.5 · details 2.1 | Ballet foil only at ≥20 mm; deckled cotton, letterpress body |
| 10 | Civil-registry / Berlin courthouse wedding | — → **Hedvig Letters Serif** | Familjen Grotesk | Card announcement: names 5 · date 2.4 | Names 12 · body 2.4 · details 2.0 | Duplex with coloured core; blind deboss names (≥10 mm) |
| 11 | Jewellery / beauty brand | — → **Aboreto** caps | Ysabeau | Wordmark 5 caps +150 · name 2.6 · details 1.8 | Launch invite: brand 12 · body 2.3 | Aboreto caps deboss beautifully; pale-gold foil on blush stock |
| 12 | Spa / wellness | — → **Marcellus** | Ysabeau | Name 4.5 · practice 2.4 caps · details 1.9 | Gift voucher: title 12 · body 2.5 | Blind deboss Marcellus (flares read as stone-cut); ink details |
| 13 | Coffee roaster | — → **Bricolage Grotesque** ExtraBold opsz 96 | DM Mono | Wordmark 8 · details 2.0 mono | Bag label: origin 10 · tasting notes 2.4 · specs 2.0 mono | S✓ at ≥3 mm ExtraBold; copper foil on black kraft tags |
| 14 | Natural-wine bar / restaurant | — → **Basteleur** Bold | Fragment Mono | Wordmark 9 · details 1.9 | Menu: title 14 · dishes 2.6 · notes 2.0 | Foil Basteleur Bold ≥10 mm; Moonlight weight in ink only |
| 15 | Creative / branding agency | ABC Favorit → **Karrik** | Fragment Mono | Wordmark 5 · name 3.0 · details 1.9 | Party invite: headline 16 · body 2.4 | Fluoro edge paint; all-ink faces, so no stroke limits |
| 16 | Tattoo studio | — → **Pirata One** | IBM Plex Mono | Wordmark 8 · artist 3.0 · details 1.9 | Flash-sale card: headline 18 · body 2.4 | Pirata ≥6 mm foils well; black foil on black reads as sheen (house rule) |
| 17 | Indie bookshop / publisher | — → **Newsreader** opsz 72 | Schibsted Grotesk | Name 4 · tagline 2.4 italic · details 1.9 | Launch invite: title 12 · body 2.6 | Letterpress in one colour; Newsreader opsz 6–14 for small text |
| 18 | Luxury real estate | — → **Kalnia** | Hanken Grotesk | Agent name 4 · agency 2.6 caps · details 1.9 | Open-house: property 16 · body 2.4 | Foil Kalnia Bold ≥16 mm on the back; ink front |
| 19 | Tech founder / startup | — → **Funnel Display** | Inter Tight | Wordmark 6 · name 3.0 · details 1.9 | Launch invite: headline 14 · body 2.4 | Holographic or raised foil on Quick Ship works (Bold ≥3.5) |
| 20 | Photographer | — → **Le Murmure** | Inter Tight | Name 8 · details 1.8 | Exhibition invite: title 24 · body 2.3 | Le Murmure fine joins: deboss ≥8 mm only; matte black stock plus white pigment foil is risky (pigment foil softens small edges) |
| 21 | Florist | — → **Fraunces** (SOFT 100, WONK 0, Black) | Instrument Sans | Wordmark 8 · name 3.0 · details 1.9 | Event card: headline 12 · body 2.4 | Fraunces Black foils at ≥8 mm; blush edge paint |
| 22 | Craft brewery / distillery tag | — → **Big Shoulders Stencil** Bold | Besley | Wordmark 8 · details 2.0 | Hang tag 2×3.5 in: name 10 · ABV/specs 2.2 | Stencil Bold ≥4 mm deboss/foil; die-cut tag |
| 23 | Birth announcement / kids brand | — → **Playwrite US Trad** | Hanken Grotesk | Name 6 (script) · details 2.0 | Baby name 16 · stats 2.6 · body 2.4 | Foil the script at ≥10 mm; pastel duplex |
| 24 | Gallery / art school | — → **Mazius Display** | Apfel Grotezk | Wordmark 10 · name 2.8 · details 1.8 | Opening invite: artist 22 · body 2.3 | Mazius hairlines: foil only at ≥20 mm; otherwise riso/letterpress ink |
| 25 | Heritage hotel / members' club | Canela → **Libre Caslon Condensed** | Ysabeau | Crest/wordmark 10 · name 3.0 · details 1.9 | Gala invite: headline 16 · body 2.5 · details 2.0 caps | Foil the wordmark at ≥12 mm in Bold; burgundy edge paint |

---

## 5. Production rules for type (feeds the renderer and the director)

- **The erosion test (do this; the estimates above are only a guide).** At final size, rasterise every foil or deboss layer at 2400 dpi, erode it by 0.3 mm (half of 0.6 mm), then dilate it by 0.3 mm. Any glyph area that vanishes failed the 0.6 mm minimum. Auto-fix order: (1) switch to a heavier weight, (2) switch to the face's display or opsz cut, (3) enlarge, (4) move the element to ink. Show the customer one sentence explaining why.
- **Small text (1.8–2.5 mm cap):** ink or letterpress only, with a minimum of 1.8 mm cap (≈7 pt). On cotton letterpress use 2.0 mm cap or more in Regular, because thin hairlines fill in.
- **Variable fonts:** the browser uses variable WOFF2. For print PDF, instantiate static instances (fontTools `varLib.instancer`) so the PDF embeds a fixed weight.
- **QR codes:** always ink (existing rule). Never set a QR caption in foil below 2.5 mm Black.

---

## 6. Licensing reality (plain English, not legal advice)

### 6.1 Specimen images as style references vs. font files
[line removed: personal]
- **The images themselves** (specimen posters, mock-ups) are copyrighted artwork. Under US law the typeface *design* is not copyrightable; the font *software* is. Germany and the EU can protect typeface designs through design rights. So imitating a look is lower risk than copying files, but it is not zero risk, and Print Peppermint is taxed and based in Berlin even though it is a US business.
- **The clean path:** render our **own specimen boards** from fonts we hold licences for (all 70 OFL faces now; paid ones once licensed) and use those as image-model references. Store the category prompt phrases (§2) as text, not as scraped images. The Pinterest reference bank Austin wants should hold links and our own renders, not mirrored copies.
- **Image models never set the final type.** Product photos are mock-ups; production artwork is re-typeset as vector with the licensed font file. This matches the existing "composite real typeset text" rule.

### 6.2 Which licence covers which part of what Studio does
| What Studio does | Licence type normally needed | OFL | Fontshare FFL v2.0 | Typical paid foundry |
|---|---|---|---|---|
[line removed: personal]
| Font shown on printpeppermint.com's own marketing pages | Web | ✓ | ✓ | Web licence (page views or per domain) |
| Customer sees and edits their design live in the browser (WOFF2 sent to their browser) | App / web-app **plus** end-user-customisation rights | ✓ | ✗ (§02 ban) | App licence; Klim explicitly excludes end-user customisation → bespoke |
| Server renders previews, SVG or PDF proofs | Server / app | ✓ | ✗ | Commercial Type: "contact us"; Monotype: server licence |
| We print the customer's product and sell it to them | Desktop/print, or a print-on-demand clause | ✓ | ✓ for artwork; but the artwork was made in Studio, which is ✗ | Pangram print licence includes "products for sale"; others vary |
| Embedding fonts in a PDF sent to the customer or printer | ePub/document embedding | ✓ (embedding allowed) | ✓ if not extractable (§03) | Usually allowed in desktop licences (subset, non-extractable) |
| Trial fonts (Pangram etc.) in dev or prototypes | Trial | n/a | n/a | Pangram trial = personal only, "as long as it is not used in a commercial project"; dev testing OK, **never in customer output** |

[line removed: personal]

### 6.3 Buy vs. get free: recommendation
- **Free (now):** the 70 OFL faces in §3a. They are legal for everything Studio does, including in-app selection and server rendering. Conditions: don't sell the font files themselves, keep the copyright and licence notices, and if a font declares a Reserved Font Name, rename it after subsetting. WOFF2-compressing unchanged data is fine. Velvetyne asks for designer and foundry credit, so add a "Type credits" page to Studio.
- **Don't use in Studio:** the Fontshare ITF faces, Creative Market fonts (its standard licence prohibits "any use that allows anyone other than the Licensee, such as an end user to customize a digital or physical end product"), and any trial font.
- **Buy (phase 2, after quotes):** 3–5 heroes that cover gaps OFL can't fill. Order of value:
  1. **Canela** (soft fashion/wedding serif that OFL lacks).
  2. **ABC Arizona** (one super-family covers serif, sans and flare).
  3. **PP Editorial New + PP Neue Montreal** (Pangram's MAU-tiered app licence fits).
  4. **Söhne** (premium neutral).
  5. **Ohno Blazeface** (cheap, distinctive, rock-and-roll).

---

## 7. What Austin should do

1. **This week:** load the OFL starter set into Studio: Inter Tight, Hanken Grotesk, Instrument Serif/Sans, Newsreader, EB Garamond, Ysabeau, Young Serif, Bodoni Moda, Kalnia, Gloock, Bricolage Grotesque, Besley, Marcellus, Aboreto, Pinyon Script, Ballet, Grenze Gotisch, DM Mono, Fragment Mono and Big Shoulders Stencil. Take the files from the google/fonts GitHub repo (`ofl/<family>/`) or Collletttivo/Velvetyne, not from third-party mirrors.
2. **Upload formats:**
   - Keep the **master TTF/OTF** (variable TTF where available, plus static OTF/TTF instances per weight) in a private bucket for server rendering and PDF export.
   - Serve **WOFF2** to the browser (variable where possible, generated with `fonttools ttLib.woff2 compress` from unchanged files).
   - For paid fonts, upload only the formats the foundry supplies for the licence bought, and never expose OTF/TTF publicly.
3. **Pull every Fontshare face out of Studio's font menu and AI prompts today** (FFL v2.0, 17 Aug 2026). If Satoshi, Clash or Zodiak are must-haves, email ITF via Fontshare for a custom licence quote.
[line removed: personal]
5. **Hard-code the ban list (§1) and the 16 categories (§2)** into the director prompt, so it chooses a category plus prompt phrase first, then a face from the OFL list.
6. **Build the erosion test (§5) into the export step** so the 0.6 mm foil/deboss rule is enforced automatically, not by eye.
7. **Stop scraping specimen images** from Creative Market, MyFonts or foundry sites. Generate Peppermint's own specimen boards from licensed fonts and use those as image-model references.
8. **Add a "Type credits" page** that lists the OFL faces with their designers (this satisfies Velvetyne's credit request), and ship `OFL.txt` alongside the font files.

---

## 8. Sources
- Fontshare licences (ITF FFL v2.0, 17 Aug 2026; OFL list): https://www.fontshare.com/licenses/itf-ffl
- Fontshare catalogue, open vs closed source: https://www.fontshare.com/?licenses=ofl
- Pangram Pangram FAQ (trial = personal use; company licences 1 year): https://pangrampangram.com/pages/faq
- Pangram Pangram EULA (Print/Web/App/Broadcast/Logo licences; 1-year licence period): https://pangrampangram.com/pages/eula
- Pangram Editorial New pricing tiers: https://pangrampangram.com/products/editorial-new
- Pangram homepage ("commercial licenses start at $40"): https://pangrampangram.com/
- Klim licences (Web/App exclude end-user customised products): https://klim.co.nz/licences/
- Klim FAQ (Calibre family 5-user US$420 example): https://klim.co.nz/faqs/
- Klim pricing blog (single style from US$60 example): https://klim.co.nz/blog/changes-to-eulas-new-pricing/
[line removed: personal]
[line removed: personal]
- Commercial Type Canela pricing: https://commercialtype.com/catalog/canela
- Commercial Type licensing FAQ (server PDF generation → contact): https://commercialtype.com/faqs
- Grilli Type GT Alpina shop (full family US$945): https://www.grillitype.com/shops/gt-alpina
- Sharp Type Ogg pricing: https://www.sharptype.co/typefaces/ogg
- Sharp Type EULA (single-brand): https://www.sharptype.co/licensing
- OH no Type, Blazeface (US$99 italic family): https://ohnotype.co/fonts/blazeface
- OH no licences: https://ohnotype.co/info/licenses
- Displaay typefaces and prices: https://displaay.net/typefaces/
- Production Type, Sainte Colombe bundle: https://productiontype.com/buy/sainte-colombe?subfamilies=saintecolombe
- Colophon (sold via MyFonts / Monotype): https://www.colophon-foundry.org/ and https://www.myfonts.com/collections/value-serif-font-colophon-foundry/
- Swiss Typefaces SangBleu and licensing: https://www.swisstypefaces.com/fonts/sangbleu/ and https://www.swisstypefaces.com/licensing/
- Lineto licence info: https://lineto.com/information/legal/legal/what-is-a-font-licence
- Monotype font-licensing FAQ (server licences for SaaS print-on-demand): https://www.monotype.com/font-licensing-explained-designers-and-brands
- Creative Market Terms of Use (scraping ban): https://creativemarket.com/terms
- Creative Market general licence (end-user customisation prohibited): https://creativemarket.com/licenses/terms/general
- Google Fonts FAQ (commercial, print, apps, logos OK): https://fonts.google.com/faq
- Google Fonts catalogue metadata (family existence and dates): https://fonts.google.com/metadata/fonts
- SIL OFL FAQ (embedding, webfonts, WOFF, subsetting = modification): https://openfontlicense.org/ofl-faq/
- Velvetyne about (libre fonts; credit request): https://velvetyne.fr/about/
- Velvetyne retired fonts: https://velvetyne.fr/news/vtf-is-dead-long-live-velvetyne/
- Collletttivo typefaces (OFL): https://www.collletttivo.it/typefaces
- The League of Moveable Type: https://www.theleagueofmoveabletype.com/
- UNCUT.wtf catalogue (licences vary per face; check each): https://uncut.wtf/
