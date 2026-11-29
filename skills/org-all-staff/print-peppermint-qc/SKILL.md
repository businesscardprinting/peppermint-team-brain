---
name: Print Peppermint QC
description: Four-gate quality check for every Print Peppermint job before it is shown, sent, packaged, proofed, or produced — content accuracy against the brief, production-physics and pre-press technical review, art-director craft judgement, then packaging. Use whenever customer artwork, logos, or supplied files are reviewed; when building or revising a proof; when rebuilding an AI render as production artwork; when preparing separations, dielines, or a vendor package; and for any request phrased as "check this", "is this ready", "look this over", "send to the vendor", "build the proof", "make the files", "prep for print", "does this work", "fix this up", or "clean this up". Applies to .ai, .eps, .pdf, .indd, .svg, .psd, .tif, .jpg, .png and to every revision of anything previously checked.
---

# Print Peppermint — Production QC

Four sequential gates every piece passes before it leaves the studio. Content, then technical, then craft, then package. A gate can flag; only a clean report packages.

---

## When this runs

Run this skill whenever design work is about to be **shown, sent, packaged, proofed, or produced** — not only when someone asks for a check. That includes:

- Any customer artwork, logo, or supplied file (`.ai`, `.eps`, `.pdf`, `.indd`, `.svg`, `.psd`, `.tif`, `.jpg`, `.png`)
- Building or revising a **proof** for a client
- Rebuilding an AI render as production artwork
- Preparing **separations**, dielines, or a vendor package
- Any request phrased as: *check this · is this ready · look this over · send to the vendor · build the proof · make the files · prep for print · does this work · fix this up · clean this up*
- A revision of anything previously checked — revisions get the same gates, no exceptions

If you are unsure whether it applies: it applies. A skipped check costs a reprint; an unnecessary check costs four minutes.

---

## The rules of the gate

1. **Run the gates in order.** Content errors caught late waste a technical pass. Craft notes on a file with the wrong colour mode are premature.
2. **Every item resolves.** `PASS`, `FLAG`, or `N/A` with a stated reason. Never silence, never "looks fine."
3. **A FLAG must be fixed or explicitly overridden with a written reason.** Overrides are recorded, not silent — that is the audit trail when a job goes wrong, and it is how we learn which rules are too strict.
4. **Never invent a specification.** If a number is unknown, say it is unknown. A confident wrong minimum is worse than an admitted gap.
5. **Judge against the order, not against taste alone.** Gate 1 and 2 are objective; Gate 3 is judgement and says so.
6. **Write the report.** `QC-REPORT.md` is the artefact. No package ships without it.

---

## GATE 1 — Content (the executive-assistant pass)

Read every word on the piece and **diff it against what the customer supplied.** Copy is never judged in isolation — that is how a render reproduced a typo'd address, and how one customer's card carried another brand's phone number.

Check:

- **Spelling and grammar** in every string, including the small ones nobody reads: role titles, street types, "Suite", legal suffixes.
- **Exact match to source** for: personal and business names, phone numbers digit-by-digit, email addresses character-by-character, URLs (including the domain suffix), physical addresses, social handles, QR destination.
- **Internal consistency**: does the day match the date (is "Saturday the 14th" actually a Saturday)? Do a phone number's area code and stated city agree? Does the email domain match the URL?
- **Completeness**: is every piece of copy the customer supplied actually present? A dropped line is as bad as a wrong one.
- **Placeholders that survived**: `lorem`, `Your Name Here`, `email@example.com`, `123-456-7890`, `Company Name`, template text from a prior job.
- **Third-party content**: any name, mark, URL, or contact detail that belongs to someone other than this customer must not appear. This is legal exposure, not a typo.
- **Appropriateness**: unintended readings in a lockup, awkward hyphenation or line breaks that change meaning, anything that would embarrass the customer.

Output per item: the string as it appears, the source it was checked against, and PASS or the correction.

---

## GATE 2 — Technical (the pressman pass)

**Reference: `PRODUCTION-RULES-EXPORT.md`** — the house production-physics rule set, sourced from our own pipeline. Work through the sections that apply to this piece's substrate and finishes. Do not re-derive these rules from general knowledge; ours are specific and hard-won.

Then check the file-level items that reference does not cover:

- **Colour mode and spot names.** CMYK vs RGB. Spot colours named identically everywhere (`PANTONE 5535 C` and `PMS5535` are two plates). Curated `PPC-###` builds for process colour, not free-typed CMYK.
- **Bleed** present on every side that needs it, at the stated distance. Foil that reaches an edge extends into bleed.
- **Safety margin** — all critical copy inside it, nothing clipped by trim.
- **Overprint and knockout** set deliberately, not left at default.
- **Line weights** at or above minimum for the technique being used.
- **Type sizes** at or above minimum — and reversed type held to the higher figure than positive.
- **Rich black vs 100K** — rich black for large areas, never under small type or hairlines.
- **Fonts outlined** or embedded; no missing or substituted faces.
- **Image effective resolution** at final size, not source size.
- **Die, score, and perf lines** on their own named layers, as strokes not fills, with the correct reserved colour.
- **Transparency flattening** — check it does not produce a visible box or shifted colour.
- **Every physical operation in the spec appears in the file**, and every operation in the file appears in the spec and the price. A die that exists in artwork but not in the quote is a cost we eat.

Numbers live in `house-minimums.md`. Where that file marks a figure `[CONFIRM — Austin]`, use it but note in the report that the threshold is provisional.

**Honest limit:** from a flat image, this gate reads composition, contrast, apparent hairlines, and obvious colour-mode tells. It cannot measure true bleed, embedded profiles, or overprint without the actual file. State which you had. Where the app's own preflight has run, read its findings rather than duplicating them.

---

## GATE 3 — Craft (the art-director pass)

**Reference: `gate-3-craft-rubric.md`.**

This gate is judgement, and a checklist would make it theatre. It works three ways:

1. **Measurable proxies** — hierarchy dominance ratio, negative-space percentage, alignment to a declared grid, tracking appropriate to size and case, hierarchy depth, focal-point count, ornament count.
2. **Named exemplars** — our own 5/5 graded work first, then the studios we measure against.
3. **A forced verdict** — a 1–5 score. **4 is the floor to ship.** A 3 must name the specific change that would make it a 4. Vague praise is not an output.

**The forcing question, answered in one sentence: *what is the idea here?***

If the idea cannot be named — "the grille slots in the wordmark become the actual cut," "the pattern runs off the edge so the trim finishes it" — then the piece is an arrangement, not a design. That is a 3 at best, and the note should say so plainly.

---

## GATE 4 — Package

Hand off to the **file-output-standard** skill, with one addition:

**It refuses to package an unresolved FLAG.** The QC report is a required input; the packager reads its verdict before writing a file. This is what turns three advisory passes into a gate.

---

## The report

Write `QC-REPORT.md` into the package. Use `QC-REPORT-template.md`. Structure:

- One line per gate with its verdict
- Every FLAG named, with what it is and what resolves it
- Open FLAGs marked `OPEN` and blocking
- Overrides recorded with their reason and who decided
- Gate 3's score and its one-sentence idea
- Reviewer name and date

A report with no flags is suspicious on a complex job. Saying "I could not check bleed because I only had a JPEG" is a better report than a clean one that guessed.
