# Override 2026-10-21 · Project archive goes to the brain repo (not Drive)

**Source:** Austin, Cowork chat, Wed 21 Oct 2026 ~16:00 UTC: "make sure we're dumping our knowledge either in the GitHub repository or in our local backup folder. I don't care." Clarified: only the Claude project context gets cleaned; **nothing is ever deleted from the GitHub repo or from his Mac.** Fold into the top of `claude/agent-ops/standing-overrides.md` at the next board run.

## Rules
1. **Archive destination = brain repo** (`businesscardprinting/peppermint-brain`, `docs/` mirror + `archive/`), not Google Drive. A doc may leave the project only once its exact current text is in the repo (copy from `project_read` results, never retyped).
2. **Never delete from the repo or the Mac copy.** The project is the working desk; the repo is the filing cabinet.
3. **Missing doc?** Search the repo before saying it's unknown (rule 13): `docs/<same path without claude/>` or `archive/`.
4. **Nightly sync gap:** a doc's `created_at` does not change when it is rewritten, so the nightly brain sync misses edits (about 300 docs were stale before today's full refresh). Until the sync compares content, any chat that rewrites a big doc should not assume the repo has its latest version.

## Done 21 Oct (Cowork)
- Full snapshot of all 904 project docs, byte-verified: repo commit `77de583` (GitHub) and `6d611be` (Austin's Mac); zip + md5 manifest at `Claude outputs/project-snapshot-2026-10-21.zip` in his local repo folder.
- Project cleaned from 100% full (2,002,279 units) to ~55%: 495 docs removed (housekeeper stubs, finished job scripts/data, built Lovable prompts, old send logs and housekeeping indexes, kickoffs, old research and closed status docs). Kept: pinned core, every doc a scheduled task reads, agent-ops, policies, playbooks, recently active status docs, the inbox.
- MESSAGE-BOARD posts from 8–14 Oct and IDEAS-INBOX folds from 9–14 Oct moved verbatim to `archive/` (commit `17abf36`); pointers left in both files.
