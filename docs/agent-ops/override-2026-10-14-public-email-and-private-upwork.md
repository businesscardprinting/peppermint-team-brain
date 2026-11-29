# Override · 2026-10-14 · public email = info@, Upwork jobs private

Source: Austin, Cowork chat (prepress engine developer search), 14 Oct 2026 ~07:15 UTC. Fold into `standing-overrides.md` on the next board run.

## 1. One public email address
- Every email address shown or published anywhere on printpeppermint.com (pages, footer, contact, JSON-LD/schema, llms.txt, agent/MCP manifests, policy pages, translations, Reply-To on customer emails) is **info@printpeppermint.com**. It is the main address and stays that way for now.
- No hello@, support@, contact@, sales@ or orders@ on the site. hello@ does not exist and bounces.
- Any agent that spots another address on the site fixes it (Lovable prompt, logged in the send log) without asking.
- Technical sender (From) addresses for transactional mail are not changed without a deliverability check.
- First fix: SITE-EMAIL-1 (`umsg_01m4wmqs3ff9z9wfg27v8m5tqp`, 14 Oct), which also covers the /letterhead redirect and the sitemap-inspiration.xml 503.

## 2. Upwork jobs are posted private (invite-only)
- From now on every Upwork job is posted with visibility **invite_only**: it isn't in search and only invited freelancers see it. This keeps outsourcing agencies out of the inbox. Invite-only costs nothing on Upwork; it is not a paid upgrade.
- Workflow: create the draft with `access: invite_only`, publish, then invite 5–10 hand-picked freelancers (find_freelancers + past shortlists). If too few invitees respond in 48 h, invite more; don't switch to public without Austin's OK.
- Applied 14 Oct to job 2109342573607035413 (prepress engine → Cloud Run). Existing proposals stay.
- Never put our email or phone in a public job post.
