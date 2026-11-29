# ARCHIVED STUB — Speed Team page budgets, content balance and caching proposal (2026-10-05)

Moved to Google Drive on 2026-10-06 ~21:00 UTC by the hourly housekeeper (red band). Verified md5/byte-for-byte before this stub replaced it.

- **Drive:** Peppermint Project Archive › 06 research, plans and status (closed) — file `speed-team__page-budgets-proposal-2026-10-05.md`, id `1_TwruVriHeueQCMptX4JP-KV4vuoGToE` (8,042 bytes).
- **What it was:** proposal for Austin (nothing sent to Lovable): which lab numbers are valid on the SSR site; a per-page-type content budget (words, DOM elements, HTML size) with "summary first, depth collapsed"; the finding that `/business-cards` and the letterpress page carry the same 246 KB inline data blob and `/paper` has 3,802 DOM elements; a free Cloudflare edge-cache plan (PERF-3c `Cache-Control` middleware + Cache Rule with login-cookie bypass + a purge Worker on `/version.json`); how to get CrUX field data (Google Cloud API key for CrUX + PSI APIs; Search Console API has no CWV endpoint).
- **Open at archive time (may be resolved since):** Austin's go on the content budget pilot (`/business-cards` + home first); PERF-3c edge cache; the Google Cloud API key for CrUX; optional Cloudflare Web Analytics / web-vitals to GA4.
- **Restore:** `mcp__Google_Drive__download_file_content` with the id above, base64-decode, write back to this path.
