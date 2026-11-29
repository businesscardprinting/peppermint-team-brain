# Override: site code goes through Lovable ONLY. No agent pushes to the `peppermint` repo.

## 2026-10-20 (Austin, Cowork): **the exception is closed. Zero direct pushes.**
"It makes me nervous when it keeps going around Lovable. I'm afraid there's going to be a code conflict that's going to make the site crash on the frontend or the backend… Let's identify that and try to stop it."

1. **No chat, agent, scheduled task or subagent commits or pushes to `businesscardprinting/peppermint`, on any branch, for any reason.** That includes "tiny" fixes, static assets, docs, tests and content files. The 19 Oct "narrow exception" below is retired.
2. **Every site change = a Lovable prompt** via `mcp__Lovable__send_message`, logged in that day's `claude/command-center/lovable-send-log-<date>.md`. If Lovable fails twice, write the exact file + diff into the prompt and tell Lovable to apply it verbatim. Still Lovable's commit, not ours.
3. **Reading is fine** (gh api, a clone for inspection, Lovable `read_file` / `get_diff`). Never request push access (`add_repo` with `access:"push"`) to `peppermint` without Austin's explicit OK in that chat.
4. **Repair exception (Austin-approved only):** when Lovable shows "Some changes were saved on a sync branch", the fix is a merge of the newest `lovable-sync-*` branch into `main` whose tree equals Lovable's latest commit (no code change), done only after Austin says yes in that chat. Never reset or force-push `main`. Recipe: fetch both tips `--depth=1`, `git commit-tree <sync tree> -p <main> -p <sync>`, check `git diff --stat <sync> <new>` is empty, push `<new>:refs/heads/main` (fast-forward, no force).
5. `peppermint-brain` and other non-site repos are unaffected.

### What triggered this (investigated 20 Oct)
- Only **two** non-Lovable commits hit `main` in October, both from interactive Cowork chats, neither from a scheduled task:
  - `5600b553`, 13 Oct, "Claude (Peppermint)": PAPER-MACRO-1 (session `session_014HgazU4o7kAcwQ1iZ38cu9`).
  - `b49319f9`, 18 Oct 10:26 UTC, "Claude (Cowork)": LOGO-SINGLE-MARK-1 (session `session_011XGp8u6zsKDban6Vw2KDqS`, the logo/type-system chat).
- Nothing was pushed on 19 or 20 Oct before the repair. The social media chat did not push.
- `b49319f` was never merged with Lovable's history. From then on, every Lovable sync failed to update `main` and saved to a new sync branch instead: 10 branches from `lovable-sync-1792321215` (18 Oct 11:00) to `lovable-sync-1792483199` (20 Oct 07:59). That is the banner Austin saw on each login. The newest branch contained all the others (73 Lovable commits ahead of `main`).
- Lovable had re-built the same logo rule itself (`c70bcb9a`, 18 Oct 12:18, with a test), so keeping Lovable's tree lost nothing.
- Live site was never affected: Lovable builds and publishes from its own history. Only the GitHub `main` copy was stale.

### Repair done (20 Oct, Austin's yes in this chat)
- Merge commit `b65c8f43` pushed to `main` (fast-forward from `b49319f`, no force). Parents: `b49319f` + `3641945` (Lovable latest, "Removed monthly cap on kits"). **0 files differ from Lovable's latest.** `main` now contains every Lovable commit.
- Rollback (only if Lovable misbehaves): Lovable's own history is untouched, and the `lovable-sync-*` branches remain as backups. Old sync branches can be deleted later by Austin; nothing reads them.
- Next: confirm the "saved on a sync branch" banner is gone the next time Austin opens Lovable, and that Lovable's next edit lands on `main` directly.

---

## 19 Oct 2026 (Austin, Cowork): original rule (exception now RETIRED, see above)
**Austin:** "I don't really mind if you're writing directly to GitHub, just as long as we don't create a code conflict… or you just tell me it's safer for stability to always build a plan and a prompt with you, and then you send the instructions directly to Lovable via MCP."

### Default: plan here, build in Lovable
1. Cowork plans and writes the prompt (lovable-prompt-architect skill) and sends it with `mcp__Lovable__send_message` (`wait=false` when the thread is busy).
2. Cowork logs the send in that day's `claude/command-center/lovable-send-log-<date>.md`.
3. Cowork reads Lovable's reply, checks the result (files, tests, raw HTML) and logs "Done".
4. Austin publishes (unchanged).

Why: Lovable owns the repo's working state, the Supabase migrations and the preview. When it doesn't know about a change, the next run can undo it or fight it ("A push replaced your Lovable work" on 10 Oct and again on 18 Oct, commit b49319f). One writer means no conflicts.

~~Exception: a direct push to `peppermint` main if small, mechanical, Lovable idle, Lovable told.~~ **Retired 20 Oct.**
