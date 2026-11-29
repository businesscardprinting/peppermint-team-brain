# Lovable release & dev playbook (2026-10-04)

Source: Lovable docs scraped 2026-10-04 (docs.lovable.dev: features/publish, features/projects/chat, features/projects/history, features/drafts, features/knowledge, integrations/lovable-mcp-server, api-reference publish-project, integrations/git-sync-overview). Written after the Manahel Odai case study sat built-but-unpublished for hours behind a 30-deep queue.

## How publishing actually works
- Publish ships **the current version of Main**. You can't pick a commit or an older version. To roll back: revert in History, then publish. A revert restores code (and edge functions), never database data.
- **Build errors block Publish** (the dialog shows "Build errors need fixing" instead). If the latest build is mid-edit or failing, nothing ships.
- MCP `deploy_project` (what Claude uses) refuses with a 400 `security_critical_findings` if the Security view has unresolved critical findings. It returned "pending" for us on 2026-10-04 with no way to check status, and the site didn't change.
- Public API: `POST /v1/projects/{id}/publish` returns a deployment id; poll `GET /v1/projects/{id}/publish/{deployment_id}` (status running/completed/error + error_class). Needs a Business plan + API key. Rate limit 10/min. This is the reliable path for agents: publish, poll, retry only `transient` errors.
- Publishing from the dialog is free; asking the chat to publish costs credits.
- GitHub pushes and merges never publish. Drafts never publish.

## The queue
- Our account still has the (deprecated) **message queue** on, which is why messages run one at a time with a queue position.
- With the queue on you can **pause, resume, reorder, edit, remove and "Send now"** queued messages in the editor chat. Nothing documented lets a publish slot between queued messages, and there's no API/MCP control for the queue.
- With the default "follow-ups" mode instead, new messages merge into the running build at its next stopping point (more collisions).

## Release window (how we publish from now on)
1. Agents stop sending new build prompts (hold them).
2. Wait for the running message to finish (`get_message` response.status = completed). If the queue is long: pause the queue in the editor.
3. Check the Security view has no critical findings and the preview builds.
4. Record `latest_commit_sha` (get_project), then publish: dialog (free) or public API + poll until completed.
5. Confirm the live URL, then resume the queue / release held prompts.
- Target: a release window at least twice a day (e.g. ~08:00 and ~20:00 Berlin), plus on demand when Austin asks for something to go live.
- Customer-facing fixes to a live dead end ship the same hour, not batched (existing incident lesson).

## Build practices that cut risk and credits
- **One feature per prompt**, with `@file` paths and a "do not touch" list. Several small changes on the same feature → one list in one message.
- **Bookmark a known-good version** in History before any big batch.
- **Investigate before building**: Chat mode (cheapest) or a narrow Plan-mode prompt naming files, before large builds.
- **Standing rules in a root `AGENTS.md`**: always read regardless of chat length. Knowledge (10k chars each) can slip in long conversations. On-demand workflows → skills.
- **Max two "Try to fix" attempts, then revert.** Blind fixes pile up hidden problems.
- Migrations: additive only; reverts never roll back data.
- **Drafts** (Lovable branches) for parallel workstreams keep Main publishable; accepts merge one at a time. Edge functions, secrets and payments only deploy from Main. MCP support for drafts is undocumented: test first.
- Claude Code / IDE work on a feature branch, merged by PR; Lovable stays on `main`; never force-push. After a merge, ask Lovable to deploy changed edge functions and run migrations.

## Not documented (don't rely on it)
Publish behaviour while the agent is running; what MCP "pending" means; deploy duration; an API to list deployments or show the live commit; CDN cache behaviour on republish; queue control via API.

## Check now
- Lovable Cloud **Test/Live environments are retired 2026-10-05**: projects move to one database, and "if your data lives in Test… your app runs on an empty Live database". Confirm our project isn't using Test/Live (or that live data is in Live).
