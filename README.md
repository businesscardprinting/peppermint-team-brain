# Peppermint Team Brain

The working knowledge of Print Peppermint for the team: Bailey, Francis, Tom, Aurora and Austin, working in the **Peppermint Team** Claude account.

**Internal only.** Nothing in this repo goes to customers. Vendor names, costs, production locations, freight routes and fulfilment partners appear here because the team needs them to do the work. They never appear in a quote, proof, message, post or file a customer sees (the firewall).

## What's here

| Path | What it is |
| --- | --- |
| `docs/` | A clean copy of the Claude Project docs (same paths as `claude/…` in the project). Playbooks, policies, standing overrides, order and quote status notes, vendor research, proofs, training. |
| `memory/` | Business memory from Austin's account, grouped by topic (production and quality, quoting, clients, vendors, brand and voice, platform and agents). |
| `skills/` | Source of the Peppermint skills the team uses. The uploaded copies in Claude are built from these. |
| `team-project-instructions.md` | The project rules: Austin's 13 and the staff version used in the Team Desk project. |
| `TEAM-PROJECT-KNOWLEDGE.md` | Which docs are loaded into the Team Desk project's knowledge, and why. Everything else is searched here. |
| `INVENTORY.md` | Connectors, scheduled agents and shared pages, and who gets what. |

## Rules

1. **Newest rule wins.** `docs/agent-ops/standing-overrides.md` beats older playbooks and skills.
2. **Firewall.** Customers never see vendor names, costs, margins, production location, freight or partners. Customers get rasters only, never source files.
3. **No secrets, no personal data.** No passwords, keys, 2FA codes, bank or card numbers, home addresses or personal phone numbers. If you find one, tell Austin and don't copy it anywhere.
4. **Read-only for the team.** Changes come from the nightly sync of Austin's project, with the same exclusions this repo was built with.

## How this copy was made

Built on 29 Nov 2026 from the private brain repo (commit `7d7de97`). Left out: personal, tax, legal, HR, finance, AI spend, company results, pay and hiring files, company sales totals, side-idea inboxes, housekeeping and send logs. Redacted in the files that stayed: personal phone numbers, home address, tax IDs, bank numbers, and lines stating company revenue, profit or pay. The full lists of what was left out and redacted are kept in Austin's private repo, not here. The secrets scan (`tools/scan_secrets.py`) was clean before the first commit.
