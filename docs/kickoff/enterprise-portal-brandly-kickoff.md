# Kickoff: Enterprise card portal (Brandly teardown → self-serve ordering for 2,000-person companies)

Written 30 Oct 2026 from Austin's brief after the Solidigm call (QR-2026-1655, Clark Gieseke + designer William Broadhurst). Self-contained: paste *"Run the kickoff in `claude/kickoff/enterprise-portal-brandly-kickoff.md`"* into a new chat in this project.

**This extends Business Accounts. It does not start a parallel team.** Business Accounts (PK pilot, Kayla = beta) already has the research: Drive archive `kickoff__business-accounts-pk-pilot-kickoff.md` (`15AWX_uAxr49iRDInJ2Rh4w6pvTaP5FtW`), portal teardown B (`1FEePKstB5s1JInLSgqIHM21P9trmvA0q`), account register A (`1UsaksbIeCGxaihpx8dapiqETZ_ZuDPTk`), data report A (`16sqiU7sJs7U8p0rshmLMVLfenvrQz3rO`), demand/AEO C (`173V1UKJPYlTqsMOC9lkvM2Z3hIy_k8ub`). Read those first; this kickoff adds the large-enterprise tier on top. Memory: `areas/business-accounts`.

## Austin's intent (his words, condensed)
- "I want us to do a thorough analysis of Brandly and how their web app is built, their UI, their UX, and how they provide this self-serve print solution for large organizations. That's obviously the niche they're serving."
- "I remember their app from a long time ago… pretty sharp, but their options are kind of limited and focused. Maybe we can do something similar and add in some of the more premium finishes."
- Pattern from today: **a fixed production plan for the executive level, and an elevated but less expensive plan for the rest of the company.** Both get real-time proofing and order placing; pay by company card on file or invoice net 30/60/90 ("I don't care").
- "For companies this big, they're probably not going to want to do the kind of manual one-on-one proofing that we do." Once a full prototype set exists for the exec card and for the cost-effective card, every later order is data entry: new hires, name/title changes, address and phone changes.
- "They get a real-time preview, they choose their quantity, they check out, boom, boom, boom… the administrative staff inside the organization doesn't get bogged down with just managing business card orders for 2,000 people."

## Why now
- Solidigm: ~2,000 employees, company cards today come from **Brandly**, which lets each person manage their own order ("the cheapest business card you can find… no dimensionality"). Clark and William currently manage the exec cards by hand. On 30 Oct Austin told them we can build them a self-serve portal "when the time comes"; the post-call email pitched it (quote msg `e011419e`).
- Solidigm is the design-partner candidate for this tier: exec card (Build C, foil + deboss) and a scaled-back staff card (Build E). See `claude/vendor-rfq/pp-onyx-2026-10-solidigm/00-status.md`.
- Don't pitch the portal to Clark again until the exec cards are approved. The order is: CEO set → exec cards → staff card → portal.

## Research (phase 1, read-only, cheap models where possible)
1. **Identify "Brandly" exactly.** Clark said "a platform called Brandly". Confirm the product, domain and owner (web search; check spelling variants and whether it is a white-label of another web-to-print engine). If it can't be pinned down in ~3 searches, write what you found and move on with the closest matches.
2. **Teardown of Brandly and 4–6 peers in the enterprise card niche** (e.g. MOO Business, Vistaprint Corporate/ProShop, PageDNA, Business Card Manager / HR-card SaaS, Lemontaps, Jukebox corporate). Teardown B already covers several of these: add Brandly and fill only the gaps. Public pages, help centers, demo videos, G2/Capterra reviews, T&Cs. No sign-ups with fake identities, no scraping behind logins.
   Capture for each: admin vs employee roles; template locking (which fields are editable); live proof engine (in-browser render vs server PDF); approval workflows (manager approves before print?); SSO/SCIM/HRIS sync; payment (card on file, PO, invoice terms, cost centers); shipping (per-person addresses, bulk to office); reorder flow; brand-guideline enforcement; finishes and stock options offered; pricing model (per order, subscription, per seat); onboarding time; review complaints.
3. **Where we win:** premium finishes on a locked template (foil, deboss, duplex, edge color), two-tier production plans per company, human quality guarantee, agents doing the proofing. Where we lose: catalog breadth, SSO, procurement checklists (SOC 2, vendor forms).

## Design (phase 2, after Austin reads phase 1)
- **Company space:** brand admin(s) (Clark, William) + employees; tiers = "Executive" (locked premium build, e.g. Build C) and "Team" (locked elevated build, e.g. Build E). Each tier has one approved master proof; employees only fill fields.
- **Employee flow:** sign in (email domain or SSO later) → pick tier they're allowed → fill name/title/phone/email/address → live preview of the real card (rendered from the master plates, not a mockup) → quantity → checkout (company card on file, or invoice net 30/60/90 billed to the company) → optional admin approval → production.
- **Admin flow:** people directory, approvals queue, spend by person/department, reorder in one click, bulk upload (CSV) for a batch of new hires, invoice download.
- **Production:** each order becomes a variable-data job against the tier's locked plates; names batched daily or weekly per tier to share setup (Austin's whole-team-at-once logic, automated). Fits the existing variable-data / spec-of-record work (`claude/production/spec-of-record/`) and the PK template-capture notes.
- **Reuse, don't rebuild:** teams table (`teams`), Business Accounts portal pieces, Stripe saved cards, proforma/invoice, multi-address shipping, PO numbers (already shipped for Kayla and Hello DMC).

## Deliverables
1. Phase 1 report as a Docs artifact (teardown table, Brandly findings with sources, where we win/lose, three build options with rough effort).
2. A one-page Austin decision card: pick the build option, design partner (Solidigm vs PK first), pricing model (per-order markup vs platform fee). Default if silent: extend the Business Accounts portal with an "Executive / Team" tier model, PK stays beta, Solidigm second.
3. Only after his pick: Lovable prompts (BUILD only, one job per message, logged in the day's send log).

## Guardrails
- Austin-only gates: Lovable publish, Stripe, pricing rules, net terms for a new customer (money), new vendors.
- Cost: research is one-off; state the expected spend (model + searches) before starting a multi-agent sweep (rule 12, `claude/policies/ai-cost-discipline.md`). No recurring tasks without a budget.
- Firewall: no vendor names, costs or production locations in anything Solidigm sees.
- Close the chat by writing `claude/business-accounts/00-status.md` (recreate it; the old one is archived) with what shipped, what's pending and the next step.
