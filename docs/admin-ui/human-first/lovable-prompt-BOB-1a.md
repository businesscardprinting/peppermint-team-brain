# BOB-1a · The staff assistant gets a name, explains before it asks, and answers in one clear shape

BUILD only, do NOT publish. Code only (no migration). No cron. AI cost per run unchanged (same models, same budgets). A NEW job.

## Why (Austin + Bailey, 22 Oct; audit of all 118 assistant runs)
Bailey: "I can't tell if I can use the AI for that yet… half the time the result is more confusing than if I'd done it myself." Austin: "We need to give it a name." Later the same day he named it: "Let's call the robot Bob."

Audit:
- Francis left 15 of 18 "request files… This request carried customer text. Go?" cards unpressed.
- 26 replies were only a card with no text.
- The firewall warning card showed on 26 staff-only chat replies.
- 8 replies used bold markdown despite the no-markdown rule.
- Duplicate quotes are already blocked (`engine.server.ts` 33-34 and 434-442), and the "Requote from notes" chip is gone (`quoteChange.test.ts:112`). Keep both as they are.
- `propose_quote_change` (change a quote in place) has 0 uses.

## 1. Name: "Bob"
- One constant `ASSISTANT_NAME = "Bob"` in `src/lib/staff-assist/` and use it everywhere the panel names itself:
  - the header;
  - the empty state;
  - tooltips and the floating button's aria-label;
  - the Desk app "More → Assistant" entry;
  - the system prompt's self-name.
- First line of the empty state: "Bob · your assistant". If `src/data/training/assistant.md` exists, change its title line and first mention to Bob. Leave the rest of that file unchanged.
- No change to access or budgets.

## 2. Go cards: code decides, and every card explains itself
- In `needsGo` (`src/lib/staff-assist/core.ts` ~174): skip the customer-text ("tainted") check for `request_files`, `post_internal_note` and `requote_this_quote` ONLY when the server knows the staff member asked for that action. Either the request came from a shortcut whose id maps to that tool, or the staff member's own typed message (not record text, not model output) contains an explicit verb for it ("request files", "ask prepress", "requote", "add a note").
  - Decide it in code from the request payload. Never let the model decide it.
  - Keep Go for real money (`estCents` above the free threshold), for anything sent outside the company, and whenever untrusted text is the only source of the instruction.
- Every Go card carries one plain sentence of what will happen, plus the cost. Examples:
  - "Ask Prepress for a print-ready PDF of the front · free"
  - "Make one photo render of the 48 pt card · about $0.30"
- The server never returns a card without a short text reply above it. If the model returns none, insert "Here's what I'd do:".
- A multi-step plan is ONE card listing the steps (✓ done / ○ will run, cost each), with **Go · run all N** and **Change the plan**.

## 3. One answer shape
- Every reply ends with three labelled lines, rendered as UI from a structured field:
  - **Done** (what it did);
  - **Need from you** (one thing, or "Nothing");
  - **Next** (who moves).
  Update the system prompt to return them as a small JSON tail. The server parses it and falls back to plain text if it's missing.
- Strip markdown bold and headers from model text on the server before display.
- On a quote page, when the staff member gives a concrete change (quantity, stock, price), prefer `propose_quote_change` and say so in the reply: "I'll change this quote, not make a new one." After **Apply**, drop the drafted customer reply into that quote's composer. If that already happens, say so and leave it.

## 4. Firewall warning: right place, never weaker
- Keep the firewall check on every customer- or vendor-facing draft card. Also run the same check when any text is inserted into a customer composer, from any source: card, copy-paste from the panel, Apply. Show the warning there.
- Remove the warning only from plain staff-chat text that isn't a draft and can't be inserted into a composer.

## Don't touch
Budgets, models, who can use it, the duplicate-quote guard, customer portal, storefront, pricing, Stripe, publish, the sidebar.

## Tests + reply
- Tests:
  - `ASSISTANT_NAME` used everywhere;
  - `needsGo`:
    - false for a shortcut that maps to `request_files`;
    - true when only record/customer text asks;
    - true for money above the threshold;
  - no card is ever returned without text;
  - the Done / Need / Next parse and its fallback;
  - markdown stripped;
  - firewall check on composer insert;
  - firewall card absent on plain chat.
- Run the full `bun run build`; fix until it exits 0.
- Reply with: commit, files, tests, and a one-line rollback.
