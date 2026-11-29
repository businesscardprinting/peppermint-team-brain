# House Accounts: plan v1 (corporate reorder portal + PK beta)

Written 2026-10-06 by the Business Accounts chat (Cowork, Austin). This doc carries out the archived kickoffs (Drive `15AWX_uAxr49iRDInJ2Rh4w6pvTaP5FtW` and `1Ehell1CMZ0IUAQna090HF4zdXYjTgqoS`).

**Raw research (Drive › AI Experimentation — Claude Records):**
- account register CSV `1UsaksbIeCGxaihpx8dapiqETZ_ZuDPTk`
- data report `16sqiU7sJs7U8p0rshmLMVLfenvrQz3rO`
- portal teardown `1FEePKstB5s1JInLSgqIHM21P9trmvA0q`
- demand, AEO and outreach `173V1UKJPYlTqsMOC9lkvM2Z3hIy_k8ub`

**Prototype (Design canvas):** https://claude.ai/artifact/EXS4n4E8kciFbEUx4UgmQT. Six screens with sample data (a made-up "Gulfline Industrial").

## 1. What the data says (Mar–Oct 2026 for messages, people and addresses; legacy Shopify dates are unreliable)

**PK Companies is one of a kind in our book.**
- 123 orders and $15.4k in the last 12 months. 2026 to date is $13.2k, about 1.9× 2025. 31 orders landed in August.
- 118 named people and 36 ship-tos. 88% of orders are one person.
- Median times from payment: 12 h to first proof, 42 h to approval (p90: 6 days), 6.7 days to ship.
- 3.3 messages per order, 84% of them written by staff. 13% of orders amended.
- Kayla owns proofs. Jocelyn S. has run everything else since June. Laura is the office manager.
- Next closest: Hello! DMC (20 orders, $12.6k, regional logo variants) and Saval Foods (16 orders, about 12 people, 4 templates).
- Watch: Mueller Homes (Kayla K.), Good Company Ships, Congruity360, Fulcrum.
- Four agencies in the top 15 are **internal only** (trade lane, never named publicly).

**Who's on the other end of the computer:** mostly **marketing coordinators** (PK, Hello, Saval, Congruity360), not office managers. The orders are small and frequent and come in waves around new hires.

**Friction, ranked** (106 customer messages, top 10 accounts):

| Rank | Friction | Messages |
|---|---|---|
| 1 | Ship-to addresses typed into chat | 22 |
| 2 | New art or holds after approval | 20 |
| 3 | Proof built wrong or from the wrong file | 17 |
| 4 | Portal or payment-link failures | 16 |
| 5 | Status chasing | 14 |
| 6 | Invoice / PO asks | 10 |
| 7 | Rush asks | 9 |
| 8 | People swaps | 9 |
| 9 | Sets vs quantity | 7 |
| 10 | Front/back mix-ups | 2 |

**None of it is a design problem.** It is data entry, approval and logistics.

**Market:**
- MOO Business and VistaPrint Pro are sales-gated and charge a membership fee ($149–699/yr; $99/yr ProShop). MOO's "bulk" means emailing a spreadsheet to a rep.
- PageDNA has the best controls: one order per spreadsheet row, and approval at field level or above a dollar threshold.
- Shopify B2B's "locations" model fits job sites.
- **No competitor has per-person reorder reminders or an in-portal feedback loop.** Reviews hit slow reprints, proofs that don't match the print, and wrong-address deliveries.

**Demand:**
- Role searches are tiny: "business cards for employees" is 40/mo but costs $25 a click. Industry terms carry the volume: real estate 3.6k, construction company 1.9k, attorney 720, contractor 390.
- ChatGPT describes our exact model for "cards for my whole company", then recommends MOO, Vistaprint or Business Card Manager. It cites us only for luxury.
- **The cheapest wins are AEO plus industry pages.**

## 2. Name

**House Accounts** (pick). A house account is the trade term for a trusted regular who is known by name, billed simply and looked after. It sounds boutique, not B2B-software. It is also distinct from the **Trade** program (resellers and agencies, discounts).

Feature names, kept short and plain:
- **The Roster** (people directory)
- **Instant proof**
- **Same again** (one-tap reorder)
- **Hire wave** (batch)
- **Job sites**
- **Press time** (changes are free until then)
- **Monthly statement**

Tiers: **House → Reserve → Signature**.

Alternatives if he hates it: "Standing Order", "Peppermint for Teams" (most SEO-literal, most generic), "Company Desk".

## 3. Feature set (each line traces to a friction or a gap)

**Ship in the PK beta:**
1. **House Account switch** on the company (`teams`). Admin turns it on per account; auto-suggested when signals fire (company domain, 3+ orders, 2+ people). The portal shell stays the same; it's a module (PH-1 owns the shell).
2. **The Roster**, seeded from order history. Each person has their card fields, default job site, last order and card history, and a status of Active or Left. *Fixes: addresses in chat, people swaps, "same as last time".*
3. **Same again.** Person → same card · 250 · same site → pay. No new proof when nothing changed. Under 30 seconds. *Fixes: reorder friction, status chasing.*
4. **Two ways to make a new card:**
   - **(a) Instant proof:** type fields into the locked template. Live render, auto-fit (shrink to a floor, then warn), phone formatting, email domain check, and a QR made from the name.
   - **(b) Upload my own file:** her current habit. Agents preflight it, convert Pantone to CMYK and proof it within the hour. Both paths run a **name-match check** (the file's name = the order line).
   - *Fixes: wrong-file proofs, front/back mix-ups, 12 h to proof.*
5. **Quantity per person** (250 / 500 / 1,000) and **ship-to per person** from saved job sites, with address validation. *Fixes: the sets confusion, addresses in chat.*
6. **Press time.** Each row can be held, swapped or cancelled until it is released to production, with no message thread. *Fixes: new art after approval (20 msgs), people swaps.*
7. **In motion board**: one line per person (Proof ready → Approved → On press → Shipped), with tracking. *Fixes: status chasing.*
8. **Beta feedback bar** on every screen: thumbs plus chips ("Works great · Faster than before · Something is broken · Confusing · I miss the old way") and one line of text. Writes to `feedback_events` with `source='customer'`, so the User Feedback Team picks it up. A weekly digest goes to Austin.

**Phase 2:**
9. **Hire wave.** Paste rows or forward HR's email. Rows become proofs, flagged when they don't fit. One approval, one PO, one charge; each person is their own order line.
10. **Roles**: requester / approver / billing (Kayla approves, Jocelyn orders and pays), with per-person notifications.
11. **Monthly statement** (Stripe invoice, net 15) plus receipts by person and PO.
12. **Template versions.** When a logo, toll-free number or services line changes, update the template once. "Worth a look" then lists the people whose cards are out of date.

**Later, only if asked or proven:** field-level approvals and spend limits, HR sync, SSO, digital/NFC card bundle, agent ordering over MCP (via the Agent Desk lane).

**Deliberately not built:**
- A separate site or login. One portal.
- Customers setting prices. A per-account price book only.
- A paid membership.

## 4. House tiers (proposal; pricing is Austin's call)

Tiers are earned by trailing-12-month House spend, **held for 12 months**, with **no fee**. Perks are mostly service, so margin is protected.

| Tier | Threshold | What it adds |
|---|---|---|
| **House** | Any company account | Everything in §3 |
| **Reserve** | $3k+ | Priority proof lane; monthly statement; **5%** off template reorders |
| **Signature** | $10k+ | **8%** off template reorders; one free rush per quarter (rush means production speed, never an in-hand promise); a yearly card review with new-finish samples (the Peppermint Pause, once a year rather than every order); a thank-you kit |

Placement today: PK → Signature, Hello DMC → Signature, Saval → House.

Cost at 8% on PK's run rate: about $1.2k/yr. It is offset by removing designer time on 120+ orders a year.

**Default if Austin is silent:** the beta launches perks-only, with the % discounts held.

## 5. How Instant proof works (build notes)

- Template = Kayla's own InDesign layout. Fields:
  - name (caps)
  - title – division
  - email
  - cell
  - toll-free (fixed)
  - QR (linko.page/<slug>)
  - division logo variant
- The back is fixed. Font is Roboto (open licence, so server rendering is clean).
- **Render:** server-side SVG → PNG preview (debounced) and print PDF/CMYK. Use the Plate Room vector engine for print. Fit rules live in `team_proof_templates.fields`.
- Reuse the empty tables `team_proof_templates`, `team_proof_batches` and `team_proof_batch_rows`. Add:
  - `team_people`: the Roster
  - `team_sites`: job sites, or `addresses.team_id` with a label
  - a per-team price book
- Rules: one person = one `order_items` line; one batch = one order.
- Until the template engine is live, the **upload path already works today** through the Orders Autopilot under the PK account brief (`claude/orders-autopilot/order-briefs/ACCOUNT-pk-companies-kayla.md`). Its `🧾 PK template capture` notes seed the Roster.

## 6. Lovable jobs (house prompt style; one at a time; log in the send log)

**Not sent yet.** The queue is parked on the security question card. Gates: Stripe (saved card) and pricing are Austin-only.

| Job | Mode | What it builds |
|---|---|---|
| **BA-0** | Plan mode | Discovery of the `team_*` tables, the hidden Team-proofing UI (PF-1), reorder (`reorder_of`) and `stripe_customer_id`. Propose migrations, additive only. |
| **BA-1** | Build | House Account switch + the Roster seeded from PK history + Same again (no re-proof when unchanged) + In motion board + beta feedback bar. |
| **BA-2** | Build | Template + Instant proof v1 for PK, plus the name-match check on the upload path. |
| **BA-3** | Build | Hire wave + per-row press-time hold/swap + per-person ship-to and PO. |
| **BA-4** | Build | Roles, notifications, monthly statement. Stripe is Austin's gate. |
| **BA-5** | Build | Tiers + the public `/business-accounts` page (H1 "Your company card, perfectly repeated.", 12 AEO FAQs, FAQPage schema) + team sections on the `/printing-for/` construction, real estate, legal, dental/medical, insurance and hospitality pages. Owner-page check per the SEO cannibalisation registry first. |

Verify each job with View-as on Kayla.

## 7. Getting more of them (ranked by yield vs effort)

1. **Win-back and expansion of existing company accounts.** Lawful under the existing relationship. Top 25 from the register get a personal note once the beta is proven.
2. **Referrals and job-change follow-ups.** When a known coordinator moves, send a short "bring your cards with you" note.
3. **The `/business-accounts` page plus industry pages, and an AEO guide**, "Best business card programs for companies (2026)", next to the guide ChatGPT already cites.
4. **Lookalike prospecting from public company research:**
   - Gulf Coast and mid-continent field services, home builders, DSOs, credit unions, staffing.
   - Hiring signals: 10+ open roles.
   - The role-based contact comes from the company's public site.
   - The best 50 get a sample pack.
   - CAN-SPAM rules apply; no cold email to the EU, UK or Canada.
5. **Exact-match Google Ads** on 4–6 terms (hand off to the Google Ads loop).
6. **LinkedIn last**, only to warm up the list.

## 8. Success metrics (PK beta)

| Metric | From | To |
|---|---|---|
| Designer minutes per PK order | — | about 0 |
| Messages per order | 3.3 | under 1 |
| Payment → proof | 12 h | under 1 h |
| Payment → approval | 42 h | same day |
| Amended orders | 13% | under 3% |
| Beta feedback | — | weekly Kayla thumbs, logged |

Then onboard Hello DMC and Saval, then 5 lookalikes.
