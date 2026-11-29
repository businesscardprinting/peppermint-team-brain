# One Brain, Many Doors: converging Studio V3, the quote form and the Agent Desk

> **Update 2026-09-30:** read `claude/studio-v3/studio-versions-audit-2026-09-30.md` first. The shared brain should be seeded from the **Studio Next engine** (Director + `evaluate()` + 37 DB rules in `sn_feasibility_rules` + `priceBand()` + plates + QA'd renders + deep-link material tray), not from the Agent Desk's `check-spec.ts`. Studio v2 is frozen; V3 is a chat UI over the `/api/public/sn/*` routes.

Written 2026-09-30 (Berlin night). This merges three threads:
- the Studio V3 vision (`claude/studio-v3-chat-art-director-vision-2026-09-30.md`)
- the conversational quote form (`/custom-quote`)
- the Agent Quote Desk shipped tonight (`claude/agent-quote-desk/overview-and-status.md`)

Read this before building any of them.

## 1. What exists today (checked in the live DB and code, 2026-09-29)

| Surface | Status | Last 30 days | Its own "brain" |
|---|---|---|---|
| Studio v1 (`/visualize`, homepage composer) | Live, the workhorse | 821 sessions | Studio prompts and laws (`.lovable/memory`) |
| Studio v2 | Allowlist test | 25 sessions | v2 engine |
| `/custom-quote` (the old quote-2 composer with a read-back, now the live form) | Live | part of about 430 form quotes per 90 days | `resolveProductIntent` + directive extraction |
| AI Print Consultant (`ai_consultant_*`) | Dormant since April 2026 | 0 | `ai-print-consultant` prompt |
| Agent Quote Desk (`/api/public/agent-desk`) | Live since tonight | new | intake prompt + `check_spec` + capabilities |
| Quote Autopilot (Cowork playbook + shadow `ai-auto-quote-response`) | Running behind admin | all new quotes | playbook + skills |
| Live chat (human) | Live | 63 conversations | none (humans) |
| **Studio V3 (Artie)** | **Vision doc only.** No Lovable project, no code | – | – |

**Duplicate work so far: none.** V3 hasn't been built, so this is the right moment to converge.

**The real risk is that we already have four separate brains**, each with its own prompt and its own copy of the rules. Drift has already happened: the backend `production-rules.ts` and `wedding-intelligence.ts` still say edge paint needs 32pt+, which breaks the locked law. The Agent Desk copied that rule tonight until we caught it. Every new surface that brings its own brain multiplies that problem.

## 2. The principle: one brain, many doors

**The brain** is built once, lives in the main Peppermint project, and every surface uses it.
- **Rulebook:** a single production-rules module plus the deterministic `check_spec`. The Studio laws, the QC skill and the playbook all feed it.
- **Brief:** one canonical brief schema. The Agent Desk brief is the seed; add design fields for brand, copy, references, mood, and the do/don't lists.
- **Toolbelt:** each of these tools is written once.
  - `lookup_capability`, `check_spec`, `attach_artwork`
  - `generate_concept`: wraps the existing Studio engine; don't write a new one
  - `render`: Nano Banana Pro production photo
  - `price`: Quick Ship ladders are instant; custom work goes through quote-builder benchmarks or the Autopilot
  - `submit_quote`, `checkout`, `handoff_vector` (Recraft)
- **Persona (Artie):** one character with three registers.
  - *Front of house:* warm, inspiring, leads by the hand.
  - *Art director:* opinionated critique and upsell ("give it more air", "+$100 for matching edge foil").
  - *Desk:* terse and structured, for other AI agents. Same knowledge, different voice.
- **Memory:** one conversation store with a `channel` (web, studio, agent, email, later WhatsApp). Generalize `agent_conversations` rather than adding a fifth set of tables.

**The doors** are thin UIs over that brain:
1. **The web chat** (V3). One conversation that replaces `/custom-quote` first, then the Studio once it wins.
2. **The Agent Desk** (MCP/REST): already live. It becomes the same brain in the desk register.
3. **The customer portal MCP** (existing, OAuth): stays for account actions.
4. **Later:** email or WhatsApp threads, and an admin copilot.

**The engine room** stays as it is. The Autopilot prices, renders and sends anything the brain can't close instantly. Over time more of it moves in-chat as confidence grows.

**Spin-off angle (Tangible):** the licensable product *is* the Agent Desk API with the brain behind it. Build it well here, then extract it. Don't start a second codebase.

## 3. The front door UX (what the customer feels)

It's one composer ("Tell us what you're making. However you'd say it.") that grows into a conversation. There are no forms, no steps UI and no three-column Studio. It's a quiet, infinite chat with rich inline cards.

The ladder, led by the hand. Each rung is optional, and the brain judges readiness:
1. **Inspire.** Read the first message back as brief chips (the `/custom-quote` read-back already does this), and show 2–3 real pieces from the portfolio that match what they described.
2. **Consult.** The master pressman asks at most 2–3 questions that matter, and teaches with comparisons and swatches (Soundtoys soft touch + spot UV vs black board + black foil).
3. **Show.** One concept, rendered as a production photo, using the Studio engine inline. One option by default, because one option closes 38% of the time versus 16% for three or more.
4. **Refine.** "Bigger name", "copper instead of gold", "add edge paint". It re-renders, re-prices and keeps the history.
5. **Price and pay.** Quick Ship specs get an instant price and checkout in the chat. Custom specs get "a specialist confirms exact pricing, usually within hours", then the Autopilot sends the full quote into the same thread.
6. **Handoff.** After payment: the Recraft vector rebuild or their finished files, then a proof.

**Escape hatches** stay visible at every rung: *Just send it to a specialist* (submits now, the equivalent of today's form), *Book a call*, *Text Austin*. Impatient customers get today's speed; curious customers get the full art-director experience.

**UI rules:**
- The chat column is the page.
- Cards for brief chips, swatches, a render, the price ladder and checkout.
- Global Inter plus the existing tokens, light and dark.
- A persona avatar, but no gimmicky theatrics on first contact. Let the character show in how he talks.

## 4. Phased plan (no duplicate work)

**Phase 0: consolidate the brain (small, no regret)**
- Fix the rulebook contradiction: remove the 32pt edge-paint minimum from `supabase/functions/_shared/production-rules.ts` and `wedding-intelligence.ts`, per the locked law.
- Move the Agent Desk's `intake-prompt`, `check-spec`, `capabilities` and `tools` into a shared `src/lib/house-brain/` (or `_shared/house-brain`) and declare that the only place rules and brief live.
- Make the desk brief the canonical brief schema.

**Phase 1: V3 prototype behind a secret, noindex route in the main project**
- Recommendation: *not* a separate Lovable project. The Studio engine, pricing, checkout, quote tables, auth and Autopilot all live in the main project, so a separate project would rebuild or duplicate all of them. A hidden route (the way `/quote-2` was run) gets all of that for free.
- Scope: the chat door with Inspire, Consult, Price (Quick Ship instant, custom goes to submit) and the escape hatches. The brain is shared with the Desk.
- Measure against `/custom-quote`: quote rate, clarification rate, time-to-quote, close rate, order value.

**Phase 2: Show and Refine**
- Wire `generate_concept` (the Studio engine) and `render` into the chat.
- Test one concept against three.

**Phase 3: give the Agent Desk the same new tools**
- Outside agents get renders and instant Quick Ship prices too.

**Phase 4: retire and replace**
- Turn off the dormant AI Consultant.
- When V3 beats `/custom-quote`, make it the quote page. When it also beats Studio v1 on session-to-quote and close rate, it replaces the Studio.

## 5. Decisions for Austin
1. Build V3 inside the main project behind a hidden route (recommended), or as a separate Lovable project as the vision doc says?
2. Persona name and how theatrical on the front door: "Artie" or "Mortimer"?
3. Instant pricing: Quick Ship instant and custom confirmed by a specialist within hours (recommended to start), or estimated custom pricing live in the chat from day one?
4. OK to run Phase 0 now? It changes the backend edge-paint rule the Studio and the wedding assistant use, which brings them in line with your locked law.
