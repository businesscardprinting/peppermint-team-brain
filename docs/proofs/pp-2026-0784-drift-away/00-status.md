# PP-2026-0784 · Jodi Cantonis @ Drift Away Luxury Lodging · status

**Order:** PP-2026-0784 (a6e16de1-f6bf-446a-96e6-ee05b8835581), paid $495 on 7 Oct 21:33 UTC from QR-2026-1141 (option 1, 1 set double-thick). Owner: Orders Autopilot.
**Spec:** 250 business cards, 3.5 × 2 in, square corners, 32pt black soft touch duplex (black-dyed board → black core, black edges; precedents 0628 and 0365 are dyed stock), soft-touch lam, hot foil both sides. Paid option also says "Rich Black CMYK Base": the CMYK flood plates are a fallback only (see Pending). Foil: **Copper foil · 115-1** (`HF-CH-115-1`). No hard date.
**Art:** PNG mockups (AI-style bevelled foil). Art Read lane 3 (rebuild). DA monogram traced locally (nothing to third parties).

## Shipped
- 7 Oct ~22:37 UTC: proof v1 + plates v01 (cmd ae1fde9e).
- 8 Oct ~17:53 UTC: proof v2 + plates v02 (run 131): Back A as sent / Back B our take (icons dropped). Jodi picked B, dropped "Blue Ridge GA" from the back.
- 8 Oct ~20:15 UTC: proof v3 + plates v03 (run 133, cmd 26967fc8, review 35af6e4d). Aurora passed the v3 art 9 Oct. "The black itself is the card" wording stands (run 145: black-dyed board).
- 9–11 Oct: silent; nudge 9 Oct, personal info@ email 9 Oct (thread 1a1227896ba2b6c1).
- 11 Oct 22:39 UTC Jodi: "Proof v3 looks fantastic!" One change: back title OWNERS → FOUNDERS, everything else exactly as shown; asked if the small text and fine logo details hold in copper.
- **11 Oct 23:12 UTC: proof v4 + back plates v04 SENT** (run 194, 33 min; cmd 397b8b09, proof b8a3ed14, review f1ca7dff, plates registered v4). Back v04 = v03 with only the `title` path replaced (Mulish 400, 7.2 pt, same tracking 0.119 em and baseline as OWNERS); every other back path geometry-identical; front = v01. Mirrored from info@ with the JPG (Gmail 1a12d3e3cd66dbeb). Her fine-detail question answered: smallest type 7 pt tagline, finest lines ~0.15 mm, the tiny ® may soften a hair. Separate Pressman PASS WITH FLAG (first sheet over-claimed "all within spec"; reworded before posting). Fidelity silent.

## Files (quote-attachments, messages/order-a6e16de1-…)
- Front (unchanged): agent-1791412458325-…FRONT_1-CMYK_v01.pdf, agent-1791412460605-…FRONT_2-HF-CH-115-1_v01.pdf, master agent-1791412470593
- **Back v04:** agent-1791760243950-…BACK_1-CMYK_v04.pdf, agent-1791760245621-…BACK_2-HF-CH-115-1_v04.pdf, master agent-1791760247965-…BACK_master_v04.svg
- Proof v4: p1 agent-1791760239786, PDF agent-1791760242328
- (v03 / v02 backs superseded.)

## Pending
- Approval of v4. 12 h nudge ~Mon 12 Oct 11:15 UTC; 24 h → Taskmaster personal touch.
- On approval: register FRONT v01 ×2 + BACK v04 ×2 as print_file, assign Hank Team (foil on black soft-touch duplex), production message (specs only), publish PR package with notify_vendor true, same run.
- **Vendor message must say:** foil plates are the job on black-dyed 32pt soft touch (black through, black edges); confirm the board is black-through before printing; the CMYK rich-black flood files are a fallback only if the board is not black-through. If the factory says white core → tell Jodi about white edges before print and correct the proof wording.
- PAY-ATTENTION (vendor): foil adhesion on soft-touch lam both sides. Back Cinzel hairlines ~0.13–0.15 mm. Gaps under the 0.15 mm floor (as in her art since v1): front ® stem-to-ring 0.057 mm; back y–l in "luxurylodging" 0.085 mm (email + web). Fatten/open at plate-making if needed; no customer action.

## Rebuild
v4: `build0784_v4.py` (kept in the run-194 session workspace, not saved here): loads the v03 back master SVG by path id and swaps only `title`. The full rebuild from her PNG is still `build0784.py` in this folder (v3 code path; set the title text to FOUNDERS, width from OWNERS' tracking 0.119 em, not width=36.8).
