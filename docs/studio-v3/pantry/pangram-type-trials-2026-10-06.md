# STUB: moved to Google Drive (housekeeper, 13 Oct 2026 00:46 UTC run)

**Drive:** `studio-v3__pantry__pangram-type-trials-2026-10-06.md`, id `1KESJD9ixNe5iVXjZn-4J-WDYY-Oo97KO`, folder "06 research, plans and status (closed)" (1Boo9rQYrEC-P6CISirqBri-AFtP-LS17). 21,186 bytes, md5-verified. The full recipe lists, licensing notes, logo facts and pipelines are there.

**What it was:** the website type-system research log, rounds 1–6 plus the Google Fonts round (6–10 Oct). **The decision is still open.** To add a new round, restore the file first (below) or start `pangram-type-trials-round7-<date>.md` and link this stub.

**Artifacts (all live):**
- Round 1 Type Trials: https://claude.ai/artifact/2Qn6h6i9rjt8siRhHA6tSL · Round 2 Pangram Type Trials: https://claude.ai/artifact/PHbiPcYfVCaMgeth9WYNEe · Round 3 House Variations: https://claude.ai/artifact/RnYxoGYZKXLZGaRDzNMv4M
- Round 4b Tan Type Systems: https://claude.ai/artifact/Pdnjic6zYTiWQ6VB51ar2r · Round 5 Creative Market: https://claude.ai/artifact/2LcoyHSPf5KdZQ6hcJB4Vt · Silver Editorial Test: https://claude.ai/artifact/7eWA3jEVZuzWe7Ny16Zuqv
- Round 6 Pangram Bench (50 systems; Austin's ratings in db `verdicts/<systemId>` `{v: love|maybe|no, note, name, dir, at}`, read with ArtifactData `list`): https://claude.ai/artifact/1aFhRXdKR3YGyFiXM7d6NH
- Type browser (traced Creative Market T1–T5, 16 Google systems, Mix mode; saved mixes in db `mixes/m<timestamp>`): https://claude.ai/artifact/RxZzo1kEz4B5zshvgAa1gL

**Picks so far:** Austin's direction pick 7 Oct = Pangram House (Editorial New Ultralight / Neue Montreal / Neue Machina Inktrap / Neue Montreal Mono). Claude's current picks: Round 6 **H1 Kyoto × Air** (runner-up H2 Writer × Air); live-test finalists Caslon & Oakes (R5) vs Juana House (R4b), Pangram House as reference, Kaguci optional; Google round E1 Caslon Condensed House.

**Status at archive time (open):**
- Waiting on Austin's Love/Maybe/No ratings in the Round 6 bench → read `verdicts`, cut to 3, build on Home, Product and Studio at full weights.
- Waiting on Austin to buy Webfont licences for finalists (Caslon, Oakes Grotesk, 403 Felgrit, Juana + Juana Sans; Kaguci optional) and Silver Editorial, and to send the Atipo family files.
- After the pick: Lovable prompt to self-host 5–7 woff2 files and swap the font tokens; Austin gates the publish.

**Lessons kept here:**
- Four *roles* (display, body, UI, numbers), not four families: 2–3 families plus a mono, ≤6–7 woff2 files (Speed Team budget).
- Live site needs the **web** licence; desktop licences don't cover webfonts. Creative Market / marketplace fonts can't go in Studio's font menu (seed use only). Check weights, €/£/ß/umlauts and small-size quality before buying.
- Heaven Mono has no €, #, $, & or @, so it can't set prices.
- Logo wordmark = Oldschool Grotesk Medium (Kilotype); recommendation is contrast with the logo, small echo in details; never a near-miss grotesk for headlines.
- AI-tell fonts to avoid: Inter, DM Sans/Mono, Instrument, Fraunces, Playfair Display, Bricolage, Geist, Space, Manrope, Figtree.

**Restore:** Google Drive `download_file_content` with the id above (base64), decode, write back to this path. Log row: `claude/housekeeping/index-2026-10-13.md` (Run 00:46).
