# STUB — archived to Google Drive (housekeeper, 2026-10-06)

**Original:** `claude/zendesk-archive/01-knowledge-mining-plan.md` (2,939 bytes, written 5 Oct 2026).
**Drive:** "Peppermint Project Archive" → folder 06 research, plans and status (closed) → `zendesk-archive__01-knowledge-mining-plan.md`, file id `1ktflz6-wNf5gCAnrzxlMlzzvXFcwEDBI` (verified byte-for-byte).

**What it was:** plan (5 Oct) to mine ~200k Zendesk tickets after the raw dump in `00-plan.md`: filter to signal (≥2 substantive staff replies, ~15–30% survive), extract with the Message Batches API into Austin voice exemplars, production knowledge (rulebook candidates), design advice, prices/outcomes, recurring questions and reprint causes; Austin approves rules; customer data anonymised and never sent beyond the Anthropic API. Rough cost: tens to low hundreds of dollars.

**Open items at archive time:** same blocker as `claude/zendesk-archive/00-plan.md` (kept in the project): Austin to supply the Zendesk subdomain + admin API token (or connect Zendesk in Composio), plan name and renewal date, which export app he paid for, and OK to create the "Zendesk Archive (read-only)" Shared Drive.

**Restore:** `mcp__Google_Drive__download_file_content` with the file id, base64-decode, and write it back to this path.
