# Studio V3: chat-first art director agent (vision seed, 2026-09-30)

Austin's idea, captured to build later in a dedicated chat.

> **Read first:** `claude/one-brain-many-doors-convergence-plan-2026-09-30.md`. V3 must share one brain with the Agent Quote Desk and the `/custom-quote` form. That means the same rulebook, brief schema, toolbelt and persona. The plan recommends building V3 behind a hidden route in the main project rather than as a separate Lovable project (decision pending with Austin).

## What it is
A public, chat-based version of what the Quote Autopilot does behind the admin. The customer talks to an art-director agent in one infinite-scroll conversation (Claude/Higgsfield style), not the three-column Studio layout. The agent:
1. Understands the brief, or takes their finished files.
2. Designs the layout, then renders a high-res production photo. It shows **one** concept by default, because data says fewer options close better (38% with 1 option vs 16% with 3+).
3. Prices it live across quantities (100 to 5,000), all-inclusive, with add-to-cart and checkout in the chat.
4. Revises on request (layout, fonts, materials, foil colors, edges). It re-renders and re-prices each time and remembers the history, compacting when needed.
5. Critiques and upsells like a real art director: "give it more air", "set the name bigger", "add matching gold edge foil for +$100". It teaches through comparisons (e.g. Soundtoys: soft touch + spot UV vs black board + black foil).
6. Knows production physics: what works, what's risky, what fails. Example: never deboss thermography, because the raised ink cracks. Sources: the house skills (print-peppermint-qc, production rules) plus research on outside experts (foil, labels, packaging, wedding suites).
7. After payment it hands off to the Recraft vector tool (vectorize low-res art or rebuild the chosen concept), or takes finished files straight to a proof.

## Persona
A named character, e.g. "Artie" or "Mortimer". A cross between a snobby Madison Avenue creative director and a grumpy 35-year master letterpress and offset pressman in an ink-stained train-conductor outfit. Opinionated, funny, educational.

## Rollout
- Build V3 as a separate Lovable test project, published at a secret URL that isn't linked from the live site. Austin plays with it first. (The convergence plan recommends a hidden route in the main project instead.)
- Later, it could spin out as Tangible.ai / Tangible.press, licensed via MCP or API with token credits to print shops, design studios and agencies.

## Building blocks already in place
- Quote Autopilot playbook: pricing, spec rules, render recipe, message voice.
- Higgsfield Nano Banana Pro renders.
- The Recraft vector tool.
- The Studio concept tables.
- Quick Ship price ladders.
- Benchmark pricing docs.
- The case-study transcripts: Soundtoys, Hansi wedding suite.
- The Agent Quote Desk (live 2026-09-29): intake brain, `check_spec`, capabilities and brief schema. These are the seed of the shared brain.
