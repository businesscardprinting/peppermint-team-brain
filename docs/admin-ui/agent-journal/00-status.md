# Agent Journal (JOURNAL-1) + the learning-loop build: status

**Goal** (Austin, 2026-10-06 ~02:00 Berlin): "make sure the humans can quickly and easily follow the chain of logic and decisions of the agents so we can best guide and redirect if needed."

At ~02:45 he added:
- customers should be able to say what they think of the render, price, spec and paper;
- the quote page should teach print vocabulary;
- every file a customer sends should be opened and previewable without downloading;
- every opportunity is a case study for a recursive self-learning loop.

**Trigger:** QR-2026-1298 (TY @ Braveheart). Case study and loop: `claude/estimating-dept/case-studies/QR-2026-1298-braveheart.md`. Rules: `claude/agent-ops/override-2026-10-06-build-to-their-art.md` (rev 2).

## Lovable jobs (build only, no publish)
| Job | State | Msgs | Prompt |
|---|---|---|---|
| JOURNAL-1 | **Done in preview.** Core commit 81d83475 (19.3 cr) + finish commit dcaf4384 (8.7 cr). **Ready for Austin to publish.** | Part 0 `umsg_01m478ee…` · go `umsg_01m47b34…` · finish `umsg_01m47gfz…` | `lovable-prompt-JOURNAL-1.md` |
| FILEPREV-1 | Queued (pre-approved), next after the jobs ahead of it | `umsg_01m47aqa…` · order `umsg_01m47ggz…` | `lovable-prompt-FILEPREV-1.md` |
| QUOTE-COACH-1 | Queued right after FILEPREV-1 (pre-approved) | `umsg_01m47ar6…` · order `umsg_01m47ggz…` | `claude/user-feedback/lovable-prompt-QUOTE-COACH-1.md` |

## JOURNAL-1: what's live and what needs publish
**Live now (DB):**
- `agent_trace_steps`, backfilled 21 days.
- RPCs: `agent_trace_add` / `agent_trace_resolve` / `get_agent_coaching` / `agent_journal_grade` / `agent_journal_redirect`. Callers must be the service role or agent staff; from `query_database`, set `request.jwt.claims` to service_role first in the same call.
- Derived send headlines show the recommended tier.
- 🤖 notes read as plain sentences.
- `attachments` column in the agent context views.
- Grader authority seeds.
- The guard's DB rule: it only holds when the unopened step is at or after the customer's latest message.

**Needs publish:**
- JournalCard + StepCoach on the quote/order pages;
- the /admin/agents Journal tab (Coverage, Needs a look, Feed, What they learned);
- the how-this-works entry;
- `/api/admin/sign-files`;
- the send guard in the app.

**Signer:** `POST /api/admin/sign-files` with `Authorization: Bearer <session token>` for owner/admin/designer/order_processor; up to 100 files, 7-day links. Scheduled agents have no session token, so they use the info@ Gmail fallback until FILEPREV-1 puts previews in the agent context.

## Agents wired
`claude/agent-ops/agent-console-protocol.md`:
- §A: read coaching at the start of every run; Journal redirects arrive as inbox notes.
- §C: the file-opening ladder (context previews → signer → info@ Gmail).
- §E: journal steps per job, covering the assumption ledger and self-review.

## QR-2026-1298
- An 11-step agent trail, with its flags resolved.
- Send headlines now read $725 → $1,820 → $1,195.
- TY replied "These are BEAUTIFUL! … tomorrow to move forward". Hot.
- Hank RFQ for the v3 spec: VQR-2026-0032.

## Next
1. **Austin publishes JOURNAL-1.** Then send a 5-line how-to to Bailey, Francis, Tom and Aurora (open a quote → Journal card → 👍/👎, correction, Redirect, "make this a rule").
2. FILEPREV-1 lands → switch §C step 1 to the previews; publish.
3. QUOTE-COACH-1 lands → confirm the zero-taps cause; publish; add customer takes to the Monday calibration.
4. One week in: Coverage ≥ 80% per agent; review the historic "not opened" flags; golden-set re-run with QR-1298 + QR-1299.
