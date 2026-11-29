# Lovable Prompt: WORKBENCH-1 · Bob gets a workbench (Claude code execution + our recipe skills + font vault)

> **Context.** On 16 Nov Cowork built PP-2026-0924's 152 guest-addressed envelope fronts (Georgia's guest sheet + Tom's master envelope PDF + two fonts → one outlined 152-page PDF, contact sheets, QC overlay, README, ZIP). Austin wants Francis, Tom, Aurora and Bailey to ask Bob for jobs like this. Bob can't today: his tools run in our server and can't execute code or font/PDF tooling. Anthropic's Messages API offers a hosted code-execution sandbox (Python 3.11, no network, preinstalled pypdf/pdfplumber/pypdfium2/reportlab/openpyxl/pillow) that can load **custom Agent Skills** (folders of instructions + scripts we upload once). Inputs go in via the Files API, outputs come back as file ids. WORKBENCH-1 wires that into Bob as one tool, adds a font vault and a skills registry, and saves the outputs on the order so BOB-SEE-1's `register_file` / `publish_print_package` can take them from there.
>
> **BUILD only. Do not publish.** One additive migration. **No new edge function**: host the server code in the existing staff-assist server code (`src/lib/staff-assist/*`), like BOB-SEE-1. No new cron.

**Design quality directive:** Linear-grade. One Go card, a progress row that says what's happening in plain words, results as canvas tiles. No raw JSON shown to staff.

---

## Part 0 · Verify before building (report what you find)
- Confirm these exist and reuse them: `TOOLS` / `sanitizeTools()` / `TOOL_NAME_RE` / Go cards / `staff_ai_runs` / budgets in `src/lib/staff-assist/engine.server.ts`; BOB-SEE-1 tools `view_files`, `register_file`, `publish_print_package`, `draft_vendor_message`, `make_dieline`; `staff_canvas_items`; the `files` registry and `file_clinic_register_version`; `agent_upload_ticket` and the order storage path pattern `quote-attachments: messages/order-<order_id>/…`.
- Confirm how the Anthropic call is made today (`ANTHROPIC_API_KEY`, direct, never the Lovable AI gateway) and reuse that client/helper. If any of the above is missing, stop and tell me.
- Check the server runtime's request time limit and whether `waitUntil` (or an equivalent) is available. A workbench job can take 1–4 minutes. Pick the safe pattern (below) and say which you used.

---

## Part 1 · Database (one additive migration, kebab-case filename)

```sql
-- Recipes we've uploaded to Anthropic as custom skills
create table public.workbench_skills (
  id uuid primary key default gen_random_uuid(),
  slug text not null,                 -- e.g. 'variable-data-envelopes'
  title text not null,
  description text,                   -- when staff/Bob should use it
  anthropic_skill_id text,            -- returned by Anthropic on upload
  anthropic_version text,             -- version string returned on upload
  zip_sha256 text not null,
  zip_storage_path text not null,     -- copy kept in our storage (bucket workbench-skills)
  status text not null default 'active', -- 'active' | 'retired' | 'upload_failed'
  uploaded_by uuid references auth.users(id),
  created_at timestamptz not null default now(),
  unique (slug, zip_sha256)
);

-- Licensed fonts the recipes may use (staff-only)
create table public.font_vault (
  id uuid primary key default gen_random_uuid(),
  family text not null,               -- 'Charcuterie Engraved'
  style text not null default 'Regular',
  file_path text not null,            -- bucket font-vault
  file_name text not null,
  license_note text not null,         -- who holds the licence (required: no unlicensed uploads)
  uploaded_by uuid references auth.users(id),
  created_at timestamptz not null default now(),
  unique (family, style)
);

-- One row per workbench job
create table public.workbench_jobs (
  id uuid primary key default gen_random_uuid(),
  run_id uuid,                        -- staff_ai_runs.id that asked for it
  user_id uuid not null references auth.users(id),
  record_kind text, record_id uuid,   -- 'order' | 'quote'
  skill_slugs text[] not null default '{}',
  instruction text not null,
  inputs jsonb not null default '[]', -- [{bucket,path,name,anthropic_file_id}]
  fonts jsonb not null default '[]',  -- [{family,style,font_vault_id,anthropic_file_id}]
  status text not null default 'queued', -- 'queued' | 'running' | 'done' | 'failed' | 'cancelled'
  container_id text,
  turns int not null default 0,
  outputs jsonb not null default '[]',-- [{name,bucket,path,size,mime,signed_url_expires}]
  summary text,                       -- Claude's final plain-English report
  error text,
  input_tokens int default 0, output_tokens int default 0,
  container_seconds int default 0, cost_cents numeric default 0,
  created_at timestamptz not null default now(), finished_at timestamptz
);
create index on public.workbench_jobs (record_id);
create index on public.workbench_jobs (user_id, created_at desc);
```
- Storage: private buckets `font-vault` and `workbench-skills` (create if missing). Outputs go to the record's existing storage (`quote-attachments`, `messages/order-<id>/workbench-<job>-<filename>`), same pattern as `agent_upload_ticket`.
- **RLS** (via existing SECURITY DEFINER helpers `is_staff()` / `has_role()`, never inline EXISTS): `workbench_skills` + `font_vault`: SELECT staff; INSERT/UPDATE/DELETE owner only (+ service role). `workbench_jobs`: SELECT staff; INSERT/UPDATE service role only (server writes); no DELETE. Buckets: staff read, owner + designer write for `font-vault`, owner write for `workbench-skills`.

---

## Part 2 · Admin pages (small, under existing admin settings)

**`/admin/workbench` (owner; designers see the Fonts tab only):**
1. **Recipes tab:** list `workbench_skills`. "Upload recipe (.zip)" (owner): store the zip in `workbench-skills`, compute sha256, then upload it to Anthropic's Skills API (`POST /v1/skills` with the `skills-2025-10-02` beta header, multipart, files under the skill's top folder; read Anthropic's docs for the exact form and reuse our Anthropic helper). Save `anthropic_skill_id` + version. A new zip for an existing slug = a new version via the Skills API versions endpoint (not a second skill). Show status, version, sha256, upload date.
2. **Fonts tab:** upload .ttf/.otf/.zip of fonts (owner, designers). A zip is unpacked server-side. **Licence note is required** ("Tom's licence", "company licence via MyFonts"…). Family and style are read from the font's name table where possible, editable. List, rename, retire.
3. **Jobs tab:** last 100 `workbench_jobs` with user, record, recipe, status, duration, cost; open → instruction, inputs, outputs (download), summary, error.

I'll upload the first recipe myself after the build: `variable-data-envelopes` (zip attached to this message, sha256 `74ea37881f5f547354b3725f1b78f832a6841f0605234a4ab57036206934badd`). **Do not commit the attached zip into the repo**; it's for the smoke test only.

---

## Part 3 · Bob tool `run_workbench_job`

Snake_case name (tool-names rule). Add it to `TOOLS` (the name test and runtime guard must pass).

```
run_workbench_job({
  instruction: string,                 // the job in plain words, e.g. "Make the guest envelope fronts from Georgia's sheet using Tom's master"
  recipe?: string,                     // workbench_skills.slug; omit = open job (no recipe)
  input_files: [{ file_id?: string, bucket?: string, path?: string }],  // from get_record / view_files; Bob picks them
  fonts?: string[]                     // font_vault family names, e.g. ["Charcuterie Engraved","Civane Norm"]
})
```
- **Always a Go card** (it spends real money and runs for minutes). The card shows: recipe, input files by name, fonts, the estimate ("about $0.50, 1–3 minutes"), and the record. Go → job row `queued`.
- **Runner** (server, reuse the Anthropic helper, direct API, our key):
  1. Upload each input and each font file to the Anthropic Files API (`files-api-2025-04-14`). The docs list CSV/Excel/JSON/XML/images/text as container upload types. **If a PDF/TTF/OTF/ZIP upload is rejected, upload it as `<name>.b64.txt` (base64)** and tell Claude in the job prompt to decode it first. Record which path worked in the job row.
  2. Call Messages with model = Sonnet (current Bob default for heavy steps; Opus only if the recipe row says so later), `tools: [{type: "code_execution_20250825", name: "code_execution"}]` (use the newest version the docs list), `container: { skills: [{type:"custom", skill_id, version:"latest"}] }` when a recipe is set, and the inputs as `container_upload` blocks. System prompt: house rules (below) + "Use the recipe skill if given; follow its SKILL.md exactly; write final deliverables to $OUTPUT_DIR; finish with a short plain-English report: what you made, page counts, anything to check, anything you refused to guess."
  3. Handle `pause_turn` by continuing with the same `container.id`. Cap 12 turns and 6 minutes wall time per job, then fail cleanly ("took too long, nothing was saved").
  4. Collect output `file_id`s from the code-execution result blocks; download each from the Files API; save to the record's storage; write `outputs`; delete the uploaded input files from Anthropic after the job (keep our copies).
  5. Write tokens, container time and `cost_cents` into the job row **and** into the asking `staff_ai_runs` row (budgets and caps keep working). Over budget mid-job → stop and say so.
- **Long-running safety:** if the request can't stay open for minutes, run the job via `waitUntil`, or advance it one Anthropic turn per call from a "Working…" card that polls every 5 s. Never block Bob's chat stream, and never double-run a job (idempotent on job id; status guards).
- **Results:** when `done`, Bob posts a results card: Claude's summary, the main file(s) as canvas tiles (PDF first page + contact sheets as images), downloads, and two buttons that call existing tools: **Add to Print files** (`register_file` for each print file, with lineage proposed from the recipe, e.g. `<ORDER>:ENV_FRONT_1-CMYK-<INK>-GUEST-ADDRESSING`) and **Publish to vendor…** (`publish_print_package` → its own Go card, unchanged). Bob never publishes or messages anyone on his own.
- **House rules in the job system prompt:** never change customer-typed names/addresses (report oddities instead); outputs follow the Peppermint file-output standard (separations/, previews/, source/, README with Hard rules / Notes / Before tooling); text outlined in print files; no customer contact details beyond the artwork itself; never invent a font: if a font is missing, stop and say which one.

## Part 4 · Bob's system prompt (add 4 lines)
- "For file-making jobs (variable data, envelopes, place cards, plates from a proof, die lines, batch conversions), use `run_workbench_job`. Pick a recipe from the Recipes list when one fits."
- "Before a workbench job, make sure you have the master file, the data sheet and the fonts. Ask for whatever is missing in one message."
- "After a job, show the contact sheet and ask the teammate to look before Add to Print files."
- Inject the active recipe list (slug + description) into context, ≤ 400 tokens.

---

## Edge cases
1. Customer sheet is a Google Sheet link, not a file: Bob says "download it as .xlsx and drop it here" (no Drive access in this job).
2. Master PDF has outlined text: the recipe stops and says so. Bob relays: "ask the designer for a live-text master or the sizes."
3. Font not in the vault: Bob names the missing family and links the Fonts tab. No job starts.
4. Anthropic 4xx/5xx or skills beta unavailable: job `failed`, real error stored, staff see "The workbench is unavailable right now; nothing was saved." Retry button re-runs as a new job.
5. A job produces 0 files: `failed` with Claude's report.
6. Outputs > 25 MB each: save, but warn on the card.
7. Two staff run the same recipe on the same record: allowed. Outputs are named with the job id, never overwritten.
8. Quote records (pre-order mock-ups): allowed; outputs saved to the quote's storage; Add to Print files is hidden on quotes.
9. The user leaves the page mid-job: the job continues; the card shows the result on return.
10. Budget caps: the Go estimate counts against the daily cap. Francis/Tom/Aurora $5/day caps stay; a recipe job should be well under.

## Build sequence
1. Part 0 report.
2. Migration (tables, indexes, RLS via helpers, buckets).
3. Anthropic Files + Skills + code-execution helpers (reuse the existing client; beta headers per the docs).
4. Runner + `run_workbench_job` tool + Go card + results card + canvas tiles.
5. `/admin/workbench` (Recipes, Fonts, Jobs).
6. Tests: tool-name test passes, guard passes; runner unit tests with a mocked API (pause_turn loop, 12-turn cap, output collection, cost write-back, idempotency); RLS tests for the three tables.
7. **Smoke (required):** one live Messages call that offers `run_workbench_job` (status ok, input_tokens > 0). One live code-execution call with no skill that writes `hello.txt` to `$OUTPUT_DIR` and gets it back (proves Files + container + download). Report the tool version string and beta headers that worked, and whether PDF/TTF uploads went in directly or as base64.
8. Report: files touched, migration name, tests, smoke results, credits used.

## Do NOT change
- Existing Bob tools' names, behaviour or Go thresholds (BOB-SEE-1, quote tools, image tools).
- `publish_print_package`, the Ops Bus, vendor portal, release/notify logic, production-plan gate.
- Customer portal, storefront, checkout, emails.
- The Quote Autopilot / Orders Autopilot agents.
- Existing storage buckets' policies (only add the two new buckets).

## Future (NOT building now)
- More recipes: place/escort cards, table numbers, numbered tickets/certificates, multi-name card sets, plates from an approved proof, die lines (move `make_dieline` into a recipe).
- Promote a recipe that runs weekly into plain server code ($0 tokens).
- Let the Orders Autopilot call the same runner.
