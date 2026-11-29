# Quick Ship / Standard pages · polish pass · 00-status

Opened Fri 23 Oct 2026 (Cowork, Austin chat: "finish, finalise and polish the new Quick Ship landing pages… really fucking good images"). Owner: this chat. Parent lane: `claude/vendor-api/00-status.md`. Naming/tiers stay with the positioning lane (`claude/positioning/kickoff-quick-ship-studio-custom.md`).

## Updated 23 Oct ~16:10 UTC

### Done
- **Audit** (live site, 1440 + 390, code at `a394032`):
  - Heroes and stock tiles were borrowed business-card photos with the old asterisk, even on letterhead, envelopes, note cards and postcards.
  - Many stock tiles were CSS placeholders (gold bars, coral border box).
  - Every Go further tile was an empty grey box.
  - /announcement-cards → Black edge collapses the layout to one column (BN-6 "photo column dropped" fallback, no image for that SKU).
  - Orphan tiles: 3 quantity tiers in 2 columns on phones; 7 stocks on /notecards; a lone Signature card on /postcards.
  - Two templates with different eyebrows ("Standard — ready to order" vs "Standard · ready to order", also repeated).
  - /greeting-cards staged page still says "ships in 3–4 days".
- **Live redirects (Cloudflare, Austin only):** /letterhead → / and /greeting-cards → /thank-you-cards at the edge (snippet `bulk_redirects_mapping_template`). All other 196 links on /quick-ship return 200.
- **Image set: 78 images, Nano Banana Pro via ElevenLabs** (Higgsfield had 1.57 credits). Flow `YHx8UK7vMorAcpSrVkz6`, about 194 variations, about $47.
  - 54 product heroes (4:5, one per STD SKU, plus a separate wedding/party set for /invitations/standard and a /greeting-cards hero).
  - 16 macro stock tiles (3:2, one shoot, format-neutral).
  - 8 Go further tiles.
  - House look: black slate, raking light, invented brands, no vendor marks, correct calipers. Letterhead and envelopes read as thin text-weight paper; hang tags show the drilled hole and no string.
  - The visible softbox in some takes was cleaned locally (`tools/desoftbox.py`).
  - Reshot: black core (tile + postcard), flat silk and pearl note cards (first takes read as folded).
- **Backups:** `peppermint-brain/docs/site/quick-ship-images-2026-10/` on Austin's Mac (web zip with SHA256SUMS, manifest JSON, shot list, prompt). Masters stay in the ElevenLabs flow history.
- **QS-IMG-1 DONE** (`umsg_01m5mqxng1fyasqqc58p9hvbc8`, 1.5 cr, ~16:05 UTC):
  - 156/156 WebP uploaded to `ai-visualizer/portfolio/quick-ship/`; all return 200, `image/webp` and matching sha256; cache 1 year, no upsert.
  - No code, no publish. Spot-checked from outside: 200.
  - Rollback: delete the folder.

- **Austin's verdict (23 Oct ~16:40 UTC):** "pretty good… clean… agency lighting, not overly stylized, fairly accurate. We can use pretty much everything for now." A few small tweaks to come when he has time; he marks them on the review page https://claude.ai/artifact/AGcQU7xfcjNC1Ezvj1KaL4 (db collection `review`, docs keyed by image id: `v` keep/hold/redo + `note`). Read it back before any redo round. QS-POLISH-1 goes as planned with this set.
- **Model test DONE ($8.87, 24 images, all via ElevenLabs):** 8 shots × A current / B NB Pro + 2 of our portfolio photos as references / C GPT Image 2 / D Seedream 5 Pro. B won 6 of 8 (tighter crops, real texture, finishes read); A won letterhead; C won kraft tag. C undersells foil and painted edges. D makes text errors and has no 4:5. Recommendation for any future evergreen redo: B (about 48¢ an image with references). The results are in the review page's "Model test" section; files are in the scratchpad `modeltest/`.

### Pending
- **QS-POLISH-1** (front end, BUILD only): wire images, no layout collapse, no orphan tiles, one page rhythm, greeting-cards finish, hole hunt. Prompt: `claude/vendor-api/quick-ship-polish/lovable-prompt-QS-POLISH-1.md`.
  - Sends Sat 24 Oct 06:05 UTC (08:05 Berlin): one wake of this chat, `trig_01BHxuo7mSg5TmFPK5QUdg84`. It first verifies the storage URLs still return 200.
- **Austin:**
  1. Delete the two Cloudflare snippet lines.
  2. Publish after reviewing the QS-POLISH-1 preview.
  3. Optional: top up Higgsfield.

### Weak spots (acceptable, noted)
- Some invitation small text shows past dates or a real venue in tiny type (H-inv-blackedge).
- Painted-edge announcement and invitation shots are fanned stacks, so they read slightly wider than 5×7.
- A few hang tags look a touch thick.
- The linen #10 envelope is a little short.

### Next
After the build lands: screenshot-check every page at 1440/390 and fix leftovers. Then Merchant feed check (STD items now qualify with their own photos).
