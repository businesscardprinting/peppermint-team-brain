# STUB: WED-REFINE-STUCK-1 prompt moved to Google Drive (housekeeper, 19 Oct 2026)

**Drive:** `studio-v3__wed-refine-stuck-2026-10-17.md`, id `1-Ajm12RyDCUkbblXguOZ90nzA8YR73pt`, folder 02 lovable prompts (1T30xX_lXnZ8Rwv5jz0SQzOsl5wAl09P7). 7,595 bytes, md5-verified.

**State:** closed. Sent 17 Oct ~20:10 UTC, done commit 9852f4c1 (17 credits), published ~20:45 UTC (deployment 529b06ee). See `claude/command-center/lovable-send-log-2026-10-17.md`.

**Lessons kept:**
- Wedding Studio refine loaded the stored brief from `visualizer_sessions.concepts` and used `brief.referenceUrl` raw; the signed `customer-files` URL expires after 1 h. Rule: every mode that reads a stored session must re-sign customer refs before use (card refine already did; wedding now does). `_shared/image-call.ts` also re-signs any expired or soon-to-expire `customer-files` ref before the first POST.
- A failed refine render must never erase the last good photo: restore previous URLs, set failure fields, send `refine_failed`, give the refine back. The UI spinner shows only when `loading` is true; otherwise a calm failure state with Try again.

**Restore:** Google Drive `download_file_content` with the id above (base64), decode, `project_write` back to this path. Row: `claude/housekeeping/index-2026-10-19.md`.
