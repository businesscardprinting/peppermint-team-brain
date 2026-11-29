# ARCHIVED STUB — Curated CMYK snap test on PP-2026-0761 (2026-10-05)

Moved to Google Drive on 2026-10-06 ~21:00 UTC by the hourly housekeeper (red band). Verified md5/byte-for-byte before this stub replaced it.

- **Drive:** Peppermint Project Archive › 06 research, plans and status (closed) — file `prepress__curated-cmyk-snap-2026-10-05.md`, id `1KcwQ79mSbHGaXBmAQKcblryqB1nxBKg4` (3,348 bytes).
- **What it was:** first test of snapping a customer colour to the nearest Curated CMYK (`ppc`, 903 rows) build, on Dustin's navy #12294D. Result: no curated build beats his C100 M78 Y15 K50 by much (ΔE00 3.5–4.5; candidates 024-1 C100 M65 Y0 K80 and 025-2 C100 M85 Y0 K55). The stored `ppc` hexes are not press-accurate (median ΔE00 8.7 vs a FOGRA39 conversion), so the engine must match in Lab through a press profile. Includes a 5-step engine sketch (intake → Lab → match → proof side by side → record).
- **Open at archive time (may be resolved since):** re-derive `ppc` library hexes from measured values; whether 025-2/024-1 is used depended on Austin's physical-card check (0761 has since moved on to v4).
- **Restore:** `mcp__Google_Drive__download_file_content` with the id above, base64-decode, write back to this path.
