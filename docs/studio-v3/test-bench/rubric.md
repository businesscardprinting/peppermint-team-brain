# Peppermint Studio test bench: grading rubric (v2, 5 Oct 2026)

*v2 adds axes 12–13 and a construction check, after Austin's "every finish is the star of its show" and "typography must be unique and fun".*

The grader is an independent checker. It sees only the customer's brief, what the Studio said (concept, spec chips, price), the photos it shipped and the flat proof. It never sees our internal QA scores, so it can't be anchored by them.

**Bar:** Austin's standard. Would a design-literate customer pay $1,000+ for this, and would Peppermint be proud to post the photo? 3 is "acceptable, nobody's excited". 5 is "I'd screenshot it and send it to a friend".

## Axes (1–5 each)

| # | Axis | 5 looks like | 1 looks like |
|---|---|---|---|
| 1 | **Idea / creativity** | One clear, clever idea tied to *this* customer (e.g. a disco-ball cat for Kater Blau) | Name centred on a card; nothing to say |
| 2 | **Uniqueness** | Couldn't be anyone else's; nothing like an Etsy/Zazzle/Canva template | Generic template look, stock ornaments, could be any brand |
| 3 | **Brief accuracy** | Every stated fact, product, quantity cue, feel and request honoured (monogram, two languages, magnetic closure…) | Wrong product or ignores stated requests |
| 4 | **Text fidelity** | Every word spelled right; names, dates and venues correct; nothing duplicated; no brief fragments ("…by the"); readable | Misspellings, garbled letters, invented or duplicated copy |
| 5 | **No hallucination** | Nothing added that the customer didn't ask for or that we can't make (no fake phone numbers, invented taglines, extra objects, impossible finishes) | Invented content, logos, people, or finishes |
| 6 | **Material accuracy** | Stock, colour, weight, foil colour, edge and construction match the spec chips and read physically right (foil catches light, letterpress bites, steel looks brushed) | Material contradicts the spec, or reads as plastic/CGI |
| 7 | **Texture** | Paper fibre, tooth, grain, deboss depth, foil micro-texture visible at macro | Smooth, waxy, airbrushed surfaces |
| 8 | **Lighting & photography** | Moody, directional, editorial; believable shadows and reflections; dark stone house set | Flat, muddy, inconsistent light; wrong set (velvet, ribbons) unless asked |
| 9 | **Reads as real (not AI)** | Could pass as a real studio product shot | Tell-tale AI: melted letters, warped edges, impossible geometry, plastic sheen, nonsense details |
| 10 | **Consistency across views** | Every photo and the flat proof show the same object, type and layout | Design changes between views |
| 11 | **Commercial wow** | Stops the scroll; worth $1,000+ | Wouldn't make anyone order |
| 12 | **Finish as star** | Every specified finish gets its moment and reads physically: letterpress *pillow* (crushed fibre, shadow in the bite), foil sheen that changes with the light, spot UV raised gloss, blind deboss/emboss depth through shadow alone, duplex/edge-paint line visible. Together they read as one cast | Finishes are named in the spec but invisible, or look printed flat |
| 13 | **Type character** | A distinctive face chosen for *this* brief, set with care (scale contrast, spacing, hierarchy); one would remember it | Default-looking sans/serif, or the same few overused fonts |

**Construction check (pass/fail, noted in `hallucinations` if failed):** the object is built the way the spec says (magnetic hinged flap ≠ lift-off lid; tuck-end mailer ≠ rigid box; metal card ≠ paper; card counts, sizes and folds right). A failed construction caps `brief` at 2.

## Output (JSON, one object per session)
```json
{
  "session": "<id>",
  "scores": {"idea":0,"uniqueness":0,"brief":0,"text":0,"hallucination":0,"material":0,"texture":0,"lighting":0,"real":0,"consistency":0,"wow":0,"finish":0,"type":0},
  "average": 0.0,
  "verdict": "SHIP | FIX | FAIL",
  "best_image": "<file>",
  "text_errors": ["exact wrong strings seen"],
  "hallucinations": ["things added that weren't asked for"],
  "top_fixes": ["max 3, concrete, phrased as an instruction to the Studio"],
  "one_line": "what Austin should know in one sentence"
}
```

**Verdict rules:**
- **FAIL** if any of these is true: text fidelity ≤ 2 on a name/date/venue; hallucination ≤ 2; no photo shipped.
- **SHIP** only if the average is ≥ 4.0, no axis is below 3, and the construction check passes.
- Otherwise **FIX**.

Score honestly: don't round up to be nice, and don't punish the Studio for things the customer never asked for.
