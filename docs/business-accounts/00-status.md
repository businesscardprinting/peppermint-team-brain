# Business Accounts · 00-status (recreated 30 Oct 2026; the old one is archived)

Updated 30 Oct 2026 by the enterprise-portal chat (Cowork, Austin). Kickoff: `claude/kickoff/enterprise-portal-brandly-kickoff.md`. It extends Business Accounts (PK pilot) with an enterprise tier; it is not a parallel team.

## Shipped this session
- **Phase 1 report (Docs artifact):** "Enterprise Card Portal — Brandly Teardown & Build Options", https://claude.ai/artifact/CsDgLX2qLu3WVkezWFP6RP. Sections:
  - bottom line
  - who Brandly is
  - Brandly screen-by-screen teardown (from Austin's test account)
  - field comparison table
  - win/lose
  - procurement asks
  - proposed product, with a flow diagram
  - three build options
  - pricing model
  - decision card
  - sources
- **Research:** 3 Sonnet agents, about 110 searches and page reads, one-off.

## Key findings
- **Brandly is a workflow company, not a printer.** Brandly, Inc. (San Mateo/Woodside CA, about 2014, bootstrapped). Founder Doug Ballinger previously founded PageDNA. Production is brokered ("7 US facilities, 300+ worldwide"). The vendor is not named; 4over is plausible but unconfirmed.
- **What Brandly has:**
  - free portal, pay per card; 14pt matte 250 = $38.99
  - SAML SSO
  - HRIS sync: Gusto, BambooHR, Rippling
  - cXML punchout
  - Net 14 invoicing
  - field locks and approvals
  - vCard+ at $99/yr
  - no SOC 2 claim
- **The gap is ours.** No one sells premium finishes through a self-serve company portal, or Executive + Team tiers in one portal.
- **What we lack:** SSO, a security questionnaire answer set, a DPA, and SOC 2 (don't promise SOC 2).

## Pending: Austin's decisions (defaults apply if silent by Fri 6 Nov)
1. Build option: B, a separate portal app (own repo, Claude Code) on the main Supabase.
2. One-week spot-colour PDF spike, internal only.
3. Design partner: engine designed for Solidigm's 2 tiers; PK goes live first.
4. Pricing: free portal + fixed per-tier price book (Austin sets the numbers).
5. Solidigm terms: card on file until Austin approves net 30.
6. SSO: phase 2. Prepare the vendor pack (W-9, COI, questionnaire, DPA) now.

## Next step
- After Austin picks: write PORTAL-0 (schema + spike), then PORTAL-1..3. BUILD only, one job per message, logged in the day's send log.
- Don't re-pitch the portal to Clark until the exec cards are approved. Order: CEO set → exec cards → staff card → portal.
- Bridge for the exec rollout: intake sheet + agent proofs (PK account-brief flow).
