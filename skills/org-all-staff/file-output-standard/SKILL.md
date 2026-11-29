---
name: file-output-standard
description: House standard for every file that leaves a Claude project as a download — print production packages (separations, previews, README) and client-facing PDFs (pitch sheets, proof sheets, one-pagers, decks). Governs package structure, folder layout, filename convention, README content, and versioning so the Print Peppermint ingest parser classifies files at high confidence on the first drop. Apply silently and by default to any deliverable the user will download, zip, or upload to the site — no need for the user to ask. Triggers on "download", "export", "zip this up", "send me the files", "production package", "separations", "proof sheet", "one-pager", "final PDF", or any point where work is handed off as files rather than shown on screen.
---

# File output standard

Every file that leaves a Claude project gets named and packaged for the Print
Peppermint ingest parser. The parser is signal-based and tolerant: nothing is
ever rejected, and a file that matches nothing lands as *Unclassified* with a
role picker. This standard is not a gate — following it buys speed, a clean
reconciliation count, and no amber flags.

**Apply it silently.** Do not explain the convention, ask permission to use it,
or offer a non-conforming alternative. Name the files correctly and move on. If
the user explicitly asks for a different name or structure, theirs wins.

---

## 0. Pick the lane first

Two lanes. Decide which before naming anything.

| Lane | When | Naming key |
|---|---|---|
| **Production package** | Files that drive a press, a die, or tooling for a specific order | Order number (`PP-2026-0510`) |
| **Client-facing document** | Anything a human reads: pitch sheet, proof sheet, one-pager, deck, spec PDF, memo | Client slug + date |

A proof sheet that ships *inside* a production package follows the package
rules (it lives in `previews/`). A proof sheet sent on its own follows the
client-facing rules.

Never mix lanes in one ZIP.

---

# LANE A — Production packages

## A1. The unit of work is the PACKAGE

One order = one package. Deliver a single ZIP (or folder) containing everything
for that order. Never send separations in one message and the preview in
another.

Name the ZIP with the order number:

```
PP-2026-0510-package-v1.zip
```

## A2. Folder layout (strongest signal the parser reads)

Folder wins over filename, so layout alone gets most files right. Always build
this structure, even for a two-file package.

```
PP-2026-0510/
├── README.md
├── separations/        ← every print/tooling file
├── previews/           ← composites, mockups, visual reference
└── source/             ← optional working files (ignored by vendors)
```

Use the canonical names `separations/` and `previews/`. Accepted equivalents
exist (`seps`, `dies`, `print`, `print-ready`, `final`, `production`, `plates`,
`tooling`, `artwork`; `preview`, `proof`, `composite`, `reference`, `mockup`,
`visual`, `comp`) — recognise them in the user's own uploads, but do not
introduce them in output.

Anything in `separations/` is treated as a print file even if the filename is
lazy. That is the safety net: when a file's role is certain but its name is
weak, correct folder placement still saves it.

## A3. Filename convention

```
NN-process-side-material.ext

05-foil-front-CYAN-144-1.svg
02-deboss-back.ai
06-diecut-outer.pdf
01-cmyk-front.pdf
```

- **Leading sequence number** (`01`, `02`, …) sets die order in the vendor
  panel. Use the same numbers the README references.
- **Name the process explicitly.** Use: `cmyk`, `foil`, `emboss`, `deboss`,
  `letterpress`, `spotuv`, `diecut`, `score`, `perf`, `edgepaint`, `pantone`,
  `varnish`, `laminate`. A colour code alone (`CYAN-144-1`) infers foil, but the
  word is stronger and removes the guess. Never use a colour name as the only
  process hint on a non-foil file.
- **Name the side**: `front` / `back` — or `interior`/`exterior`, `lid`/`base`,
  `panel` for boxes. One tool per side.
- **Only claim both sides when true**: `front-back`, `both-sides`, `2-sides`,
  `duplex`. Writing `front-back` on a front-only file makes reconciliation
  report a missing die.
- **Include the material code** where one exists: foil codes (`CYAN-144-1`,
  `PIGMENT-CREAM`, `171M`), Pantone (`PMS 2965 C`), paper (`Colorplan Ebony`,
  `Gmund …`). These resolve against the registries and surface to the vendor.
- Order of tokens and choice of separator do not matter — matching is
  case-insensitive across `-`, `_`, `.`, and spaces. Prefer no spaces. Never
  use emoji or `#`, `%`, `&`.

## A4. One file per die, per side

Reconciliation counts separations against the order spec. An order with 2 foils
plus a blind deboss across front and back expects **5** separations.

- Two distinct foils = two distinct files per side. Never one merged artboard.
- Do not ship a combined front+back artboard alongside per-side dies — it reads
  as an extra die. If it must be included, put it in `previews/`.
- Every separation: vector, 100% K or single spot, no transparency, no effects,
  trim + bleed marks consistent across the set.

## A5. Previews are flattened raster

- JPG — PNG only if transparency is genuinely needed. Flattened, RGB, ~2000px
  on the long edge, under ~5MB.
- Never a layered PSD or AI as the preview.
- One front, one back: `preview-front.jpg`, `preview-back.jpg`. Or a single
  `composite.jpg`.
- Previews are excluded from the vendor "download all" and badged REFERENCE
  ONLY. Never hide a print file among them, and never name a preview like a die
  (`front.pdf` gets counted as a separation).

## A6. README.md — always write one

Markdown, at the package root. Three sections are parsed structurally; use
these exact headings.

```markdown
## Hard rules
- Trim 89 × 51mm, 600gsm Colorplan Ebony, square corners.
- NO CMYK on this job.
- Die 05 is an INVERSE stamp — do not invert.

## Notes
- 05: inverse stamp, do not invert.
- 06: outer knife only, no interior cuts.

## Before tooling
- [ ] Confirm foil CYAN-144-1 availability
- [ ] Check registration front to back
```

- **Hard rules** — short imperative lines; they render at the top of the
  vendor's spec header.
- **Notes** — reference each file by sequence number or filename; the note
  rides next to that die in the vendor's list. Plain prose, no checkbox
  prefixes here.
- **Before tooling** — `- [ ]` items become real, logged checkboxes the vendor
  ticks. Checkboxes belong only in this section.

Also include, free-form: trim size, stock + gsm, corner style, foil/Pantone
codes, quantity, and anything that supersedes an earlier version.

## A7. Versioning

- Never overwrite. A revised package is `…-v2.zip`, and its README opens with
  `Supersedes v1 — <what changed>`.
- Keep sequence numbers stable across versions so notes still line up.

## A8. Things that quietly cause problems

- Nested ZIPs inside the ZIP.
- `Final_FINAL_v3_use-this.ai` — no signal, lands unclassified.
- `__MACOSX/`, `.DS_Store` — harmless but noise; leave them out.
- Print files stored outside `separations/` **and** unnamed for process.
- A preview named like a die.
- Colour names as the only process hint on non-foil files.

---

# LANE B — Client-facing documents

Anything a person reads rather than a press consumes: pitch sheets, proof
sheets, one-pagers, spec PDFs, decks, memos, exported illustrations and social
assets.

## B1. Filename convention

```
client-slug-type-YYYY-MM-DD-vN.ext

acme-dental-hero-2026-08-07-v1.png
acme-proof-sheet-2026-08-07-v1.pdf
peppermint-letterpress-guide-2026-08-07-v2.pdf
```

- **client-slug** — lowercase, hyphenated, stable across every file for that
  client (`acme-dental`, `peppermint` for own-brand work). Reuse the
  slug already in play; never invent a second one for the same client.
- **type** — what the thing is, in the words the team uses: `proof-sheet`,
  `pitch`, `one-pager`, `quote`, `deck`, `blog-hero`, `social`, `spec`.
- **date** — ISO `YYYY-MM-DD`, the date the file is produced.
- **version** — always explicit, always starting at `v1`. Never overwrite; a
  revision increments.
- Lowercase, hyphens only. No spaces, no emoji, no `#`, `%`, `&`, no
  `final`/`FINAL`/`use-this`.

## B2. Multi-file client deliverables

Two or more related documents ship as one ZIP named the same way, with the type
describing the set:

```
acme-pitch-package-2026-08-07-v1.zip
├── acme-proof-sheet-2026-08-07-v1.pdf
├── acme-pitch-2026-08-07-v1.pdf
└── previews/
    └── acme-mockup-front-2026-08-07-v1.jpg
```

Flat is fine below ~4 files. Use `previews/` for raster reference the client
should not mistake for a print file.

## B3. Format defaults

- **Documents and sheets** → PDF, print-based, correct page size for the medium.
- **Structured output (admin JSON quotes and similar)** → keep whatever schema
  the receiving system requires; apply only the filename rule from B1, never
  reformat the payload to fit this standard.
- **Images** → JPG, RGB, ~2000px long edge for previews and web; PNG only for
  genuine transparency.
- **Never** hand over a layered working file as the deliverable unless asked.

---

## Reconciling with the ingest

Every parse is logged, and new synonyms — the team's word for a dieline, a
folder naming habit — can be added to the vocabulary from the admin console
without a code change. If a habit here reads badly on ingest, the fix is to
teach the parser the token, not to abandon the convention. Report the token
rather than silently changing the naming.
