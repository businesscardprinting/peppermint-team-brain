# PP-2026-0907 · Don · Calla Notte cards: plate status

**26 Oct 2026, ~19:20 UTC (Plate Room run, File Clinic 6aec0a96)**

## Shipped
- v01 plates built from the customer's option B (front) and back proof v5 (2100×1200 = 600 ppi at trim), uploaded to the order (internal note, Ops Bus cmd 3cece5a3, done):
  - FRONT_1-LASERCUT-TOPSHEET (L1: script silhouette, 13 counters drop out per Don's islands rule, + moon)
  - FRONT_2-HF-AQUA, FRONT_3-HF-BRONZE (L2 front, 0.15 mm trap under the cut edge)
  - BACK_1-HF-AQUA (script + QR panel in aqua foil per Don 24 Oct; 29×29, 0.762 mm modules, 4-module quiet zone, decodes https://callanotte.com)
  - BACK_2-HF-WHITE (tagline Liberation Serif Italic 7.32 pt; phone/email Liberation Sans 6.60/5.76 pt, outlined)
  - Comparison PNG (100% + 400% overlays) + README PDF.
- Pressman: K100 only, no fonts or images, TrimBox + 1/16 in bleed, overlap 0, fidelity silent (IoU ≥ 0.99 on script, moon and back script; QR 1.000). Six glyph pairs were opened to the 0.15 mm foil gap.
- Method: the art was clean, flat and designer-made, so the script and moon were traced directly on the source (colour separation, 4× sub-pixel edge, potrace). No AI redraw and no paid AI calls.

## Pending
- **Not registered as file versions:** `file_clinic_register_version` refused ("staff only") because the agent SQL path isn't staff. Tom or Francis should register the plates from the internal note. The durable fix is a staff-scoped Ops Bus command for plate registration.
- PAY-ATTENTION: the tagline's serif hairlines are under 0.10 mm, and the phone (6.6 pt) and email (5.8 pt) are under the 7 pt guide for foil type. Both are kept at the customer's size; white ink is the fallback.
- The 0.15 mm foil trap is our choice. The Velvet Copa (0675) plates couldn't be opened from this run (private bucket), so match them if they differ.
- Proof v1 (Tom) needs Don's approval before anything is cut. Include one photo render from these plates per the art-fidelity policy.

## Next step
Tom builds proof v1 from these plates, registers the plates, and the Orders Autopilot sends the proof.
