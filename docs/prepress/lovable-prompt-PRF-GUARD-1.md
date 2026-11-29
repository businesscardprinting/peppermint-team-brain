# STUB: PRF-GUARD-1 prompt archived to Google Drive (housekeeper, 20 Oct 2026 02:46 UTC run)

**Drive:** `prepress__lovable-prompt-PRF-GUARD-1.md`, id `1KDtxIoxtHLZEoE_EIjeSm0ZF94MjlnLX`, folder 02 lovable prompts (1T30xX_lXnZ8Rwv5jz0SQzOsl5wAl09P7). 8,302 bytes, md5-verified.

**What it was:** server-side `prf_preflight` for print packages. BLOCK flags: TEMPLATE_STROKE, TEMPLATE_SPOT, TEMPLATE_LAYER, CROP_MARKS, NOT_A_PLATE, NO_BLEED, DIE_HAS_ART. RISK flags: EXTRA_PAGES, MASK_NOT_K, EDGE_BORDER. Agents can never publish over a BLOCK; staff override needs a typed reason. Proofs go to `reference/`, never in the vendor zip. Backfill is read-only plus one Needs-you card. Origin: PP-2026-0804 (13 Oct), no bleed on 2" rounds. Sent 16 Oct 06:06 UTC (`umsg_01m51n1yege21bwvxvscq6dz2h`), built; ACTIVE-BOARD lists it under "awaiting Austin's publish". Reference scanner: `claude/prepress/prf_scan.py`. Audit: `claude/prepress/prf-audit-2026-10-13.md`. Rule: `claude/agent-ops/override-2026-10-13-print-files-only-what-prints.md`.

**Restore:** Google Drive `download_file_content` with the id above (base64), decode, `project_write` back to this path.
