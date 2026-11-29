# Override · 2026-11-01 · Minimum type sizes: prepress must stop it before press

Source: Austin, Cowork chat, 1 Nov 2026, on RPP-2026-0600 (Natalie @ Gitel Care, VIP Guest Pass). The v5 card shipped with a 1.14 mm raised-gold tagline that filled in, and the v6 reprint proof still had back text around 0.9 mm. Austin: "the text is WAY too small... this should have been caught by our pre-press proofing agent team and/or human designers team before it ever went to press." Fold into `standing-overrides.md` and the prepress/proofing playbooks on the next board run.

## Rule
Every proof and print file is checked against these minimums before it goes to the customer AND before it goes to a vendor. Anything under a minimum is a hard stop: fix the layout (enlarge, rearrange, drop decoration) or tell the customer plainly and offer the fix. Never send it through with only a note.

| Process | Minimum text | Minimum stroke | Minimum counter / gap | Rules / lines |
|---|---|---|---|---|
| Raised foil (raised gold etc.) | cap height 2.0 mm (~8 pt) | 0.30 mm | 0.35 mm | 0.25 mm |
| Flat hot foil | cap height 1.6 mm (~6.5–7 pt) | 0.20 mm | 0.25 mm | 0.20 mm |
| White ink / opaque ink on dark stock | 7 pt (cap 1.75 mm) | 0.18 mm | 0.20 mm | 0.15 mm |
| Standard CMYK on white | 6 pt | 0.10 mm | — | 0.10 mm |
| QR codes | 0.75 in square + quiet zone | — | — | — |

- Where `production-rules.md` or a vendor's own rule is stricter, the stricter one wins.
- Owners: the Orders Autopilot / prepress proofing agent runs the measurement on every proof (cap height, stroke, counters) and records the smallest values in the proof note. Tom / Aurora check it on every human-made proof. A proof without the measurement line is not ready.
- When a customer's own design is under the minimum, the proof message says so in one plain line and shows the fixed version; the customer approves the fixed version.
- Case: RPP-2026-0600, 3 alternative layouts being built 1 Nov (`claude/quality/` case to follow).
